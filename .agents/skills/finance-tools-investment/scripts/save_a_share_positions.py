#!/usr/bin/env python3
"""将核实的 A 股仓位写入投资任务 manifest。"""

import argparse
import fcntl
import json
import re
from collections import defaultdict
from pathlib import Path

from position_data import instant, load, text_required, write_private


def account_times(snapshot):
    if snapshot["currency"] != "CNY" or not isinstance(snapshot["accounts"], list) or not snapshot["accounts"]:
        raise ValueError("需要完整的人民币股票账户快照")
    text_required(snapshot["source"], "source")
    times = defaultdict(list)
    for account in snapshot["accounts"]:
        name = text_required(account["name"], "name")
        group = account["group"]
        if group not in ("fund_key", "rzrq_fund_key", "manual_id"):
            raise ValueError("未知股票账户分组")
        if not isinstance(account["holdings"], list) or not all(isinstance(item, dict) for item in account["holdings"]):
            raise ValueError("需要股票持仓明细")
        for field in ("total_asset", "available_funds", "total_market_value", "total_liability", "position_ratio"):
            value = account[field]
            if not isinstance(value, str) or not re.fullmatch(r"-?[0-9]+(?:\.[0-9]+)?", value):
                raise ValueError(field + " 必须为十进制字符串")
        times[(group, name)].append(instant(account["synced_at"], "synced_at"))
    return times


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--task-dir", type=Path, required=True)
    args = parser.parse_args()
    try:
        incoming = load(args.input)
        incoming_times = account_times(incoming)
        manifest = args.task_dir / "manifest.json"
        with (args.task_dir / "private/.positions.lock").open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            current = load(manifest)
            if "a_share" in current:
                for key, times in account_times(current["a_share"]).items():
                    updated = incoming_times.get(key, [])
                    if any(new < old for old, new in zip(sorted(times, reverse=True), sorted(updated, reverse=True))):
                        raise ValueError("A 股账户快照早于 manifest 中的记录")
            current["a_share"] = incoming
            write_private(manifest, json.dumps(current, ensure_ascii=False, indent=2) + "\n")
    except (OSError, ValueError, TypeError, KeyError) as error:
        parser.exit(2, f"输入错误：{error}\n")


if __name__ == "__main__":
    main()
