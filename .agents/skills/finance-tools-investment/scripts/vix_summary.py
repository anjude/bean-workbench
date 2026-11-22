#!/usr/bin/env python3
"""从 Cboe CSV 计算日报所需的 VIX 摘要。"""

import argparse
import csv
import json
from datetime import datetime
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path


def percentile(history, latest):
    if not history:
        return None
    count = sum(close <= latest for close in history)
    return int((Decimal(100 * count) / len(history)).quantize(
        Decimal("1"), rounding=ROUND_HALF_UP))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    args = parser.parse_args()
    try:
        closes = {}
        with args.csv.open(newline="", encoding="utf-8-sig") as stream:
            for row in csv.DictReader(stream):
                day = datetime.strptime(row["DATE"], "%m/%d/%Y").date()
                close = Decimal(row["CLOSE"])
                if day.year < 1990:
                    continue
                if not close.is_finite() or close <= 0 or (day in closes and closes[day] != close):
                    raise ValueError(f"无效或冲突的收盘记录 {day}")
                closes[day] = close
        ordered = sorted(closes.items())
        if len(ordered) < 3:
            raise ValueError("至少需要三个有效交易日")
        history = [close for _, close in ordered[:-1]]
        latest = ordered[-1][1]
        print(json.dumps({
            "recent_closes": [{"date": day.isoformat(), "close": str(close)}
                              for day, close in ordered[-3:]],
            "change_points": str(latest - ordered[-2][1]),
            "percentile_252": percentile(history[-252:], latest) if len(history) >= 252 else None,
            "percentile_since_1990": percentile(history, latest) if ordered[0][0].year == 1990 else None,
        }))
    except (OSError, ValueError, KeyError, TypeError, InvalidOperation) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
