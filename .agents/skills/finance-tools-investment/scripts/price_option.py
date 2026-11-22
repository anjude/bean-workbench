#!/usr/bin/env python3
"""以结构化输入估算美式期权和滚仓净收。"""

import argparse
import json
import math
from datetime import datetime
from pathlib import Path


def timestamp(value):
    time = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if time.utcoffset() is None:
        raise ValueError("定价时间和到期时间必须包含时区")
    return time


def price(leg, spot, as_of, steps):
    strike = float(leg["strike"])
    volatility = float(leg["volatility"])
    rate = float(leg["rate"])
    dividend = float(leg["dividend_yield"])
    right = leg["right"]
    inputs = (spot, strike, volatility, rate, dividend)
    if not all(map(math.isfinite, inputs)) or min(spot, strike, volatility) <= 0:
        raise ValueError("标的价、行权价和波动率须为正，所有输入须为有限数")
    if right not in ("P", "C"):
        raise ValueError("right 必须为 P 或 C")
    years = (timestamp(leg["expires_at"]) - as_of).total_seconds() / (365 * 86400)
    if years <= 0:
        raise ValueError("定价时点须早于到期时点")

    direction = 1 if right == "C" else -1

    def intrinsic(stock):
        return max(0.0, direction * (stock - strike))

    dt = years / steps
    log_up = volatility * math.sqrt(dt)
    up = math.exp(log_up)
    down = 1 / up
    probability = (math.exp((rate - dividend) * dt) - down) / (up - down)
    if not 0 <= probability <= 1:
        raise ValueError("当前输入的二叉树概率越界，请核对利率、波动率或增加步数")
    discount = math.exp(-rate * dt)
    values = [intrinsic(spot * math.exp((2 * i - steps) * log_up))
              for i in range(steps + 1)]
    for level in range(steps - 1, -1, -1):
        for i in range(level + 1):
            continuation = discount * ((1 - probability) * values[i] + probability * values[i + 1])
            values[i] = max(continuation, intrinsic(spot * math.exp((2 * i - level) * log_up)))
    return values[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        steps = data.get("steps", 500)
        if type(steps) is not int or not 1 <= steps <= 5000:
            raise ValueError("steps 须为 1 至 5000 的整数")
        as_of = timestamp(data["as_of"])
        spot = float(data["spot"])
        result = {"model": "CRR", "as_of": data["as_of"], "steps": steps}
        if "leg" in data:
            if "old_leg" in data or "new_leg" in data:
                raise ValueError("单腿和滚仓输入二选一")
            result["price_per_share"] = round(price(data["leg"], spot, as_of, steps), 8)
        else:
            contracts, multiplier = data["contracts"], data["multiplier"]
            if any(type(value) is not int or value <= 0 for value in (contracts, multiplier)):
                raise ValueError("张数和乘数须为正整数")
            old = price(data["old_leg"], spot, as_of, steps)
            new = price(data["new_leg"], spot, as_of, steps)
            result.update(old_price_per_share=round(old, 8),
                          new_price_per_share=round(new, 8),
                          model_net_credit=round((new - old) * contracts * multiplier, 2))
        print(json.dumps(result, allow_nan=False))
    except (OSError, ValueError, TypeError, KeyError, AttributeError, OverflowError, ZeroDivisionError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
