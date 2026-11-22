#!/usr/bin/env python3
"""将 IBKR 已成交记录按上海成交日补入日志。"""

import argparse
import fcntl
import json
from pathlib import Path
from zoneinfo import ZoneInfo

from position_data import instant, load, number, text_required, write_private


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="IBKR 成交查询的结构化 JSON")
    parser.add_argument("--task-dir", type=Path, required=True)
    args = parser.parse_args()
    try:
        trades = load(args.input)["trades"]
        if not isinstance(trades, list):
            raise ValueError("trades 必须为列表")
        timezone = ZoneInfo("Asia/Shanghai")
        pending = []
        for row in trades:
            trade_id = text_required(row.get("trade_id"), "trade_id")
            when = instant(row.get("trade_time"), "trade_time")
            text_required(row.get("symbol"), "symbol")
            text_required(row.get("side"), "side")
            number(row.get("size"), "size", positive=True)
            number(row.get("price"), "price")
            pending.append((when, trade_id, row))

        logs = args.task_dir / "private" / "logs"
        logs.mkdir(mode=0o700, parents=True, exist_ok=True)
        with (logs / ".executions.lock").open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            files = {p: load(p) for p in logs.glob("*-executions-ibkr.json")}
            seen = {row["trade_id"] for data in files.values() for row in data["executions"]}
            changed = set()
            added = 0
            for when, trade_id, row in sorted(pending, key=lambda item: (item[0], item[1])):
                if trade_id in seen:
                    continue
                day = when.astimezone(timezone).date().isoformat()
                path = logs / f"{day}-executions-ibkr.json"
                data = files.setdefault(path, {"schema_version": 1, "source": "IBKR", "executions": []})
                data["executions"].append(row)
                changed.add(path)
                seen.add(trade_id)
                added += 1
            for path in sorted(changed):
                data = files[path]
                data["executions"].sort(key=lambda row: (instant(row["trade_time"], "trade_time"), row["trade_id"]))
                write_private(path, json.dumps(data, ensure_ascii=False, indent=2) + "\n")
        print(json.dumps({"received": len(pending), "added": added, "updated_files": len(changed)}))
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as error:
        parser.exit(2, f"输入错误：{error}\n")


if __name__ == "__main__":
    main()
