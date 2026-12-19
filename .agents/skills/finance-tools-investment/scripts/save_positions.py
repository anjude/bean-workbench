#!/usr/bin/env python3
"""保存经过核对的结构化持仓，并归档当日快照。"""

import argparse
import fcntl
import json
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

from position_data import instant, load, validate_portfolio, write_private


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--task-dir", type=Path, required=True)
    args = parser.parse_args()
    try:
        manifest = args.task_dir / "manifest.json"
        incoming = validate_portfolio(load(args.input))
        if "holdings" not in incoming or incoming.get("snapshot_complete") is not True:
            raise ValueError("需要已核对的完整分标的持仓")
        observed = instant(incoming["as_of"], "as_of")
        archive = args.task_dir / "private/logs" / (
            observed.astimezone(ZoneInfo("Asia/Shanghai")).date().isoformat() + "-positions.json"
        )
        with (args.task_dir / "private/.positions.lock").open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            current = validate_portfolio(load(manifest))
            if observed < instant(current["as_of"], "manifest.as_of"):
                raise ValueError("持仓快照早于当前 manifest")
            if current["account"] != incoming["account"]:
                raise ValueError("持仓同步不能同时改写账户参数")
            saved_at = datetime.now(timezone.utc)
            for symbol, holding in incoming["holdings"].items():
                previous = current.get("holdings", {}).get(symbol, {})
                cache = dict(previous.get("iv_cache", {}))
                for contract, entry in holding.get("iv_cache", {}).items():
                    entry_as_of = instant(entry["as_of"], "iv_cache.as_of")
                    if entry_as_of > saved_at:
                        raise ValueError("IV 时点晚于写入时间")
                    older = cache.get(contract)
                    if older is None or entry_as_of >= instant(older["as_of"], "iv_cache.as_of"):
                        cache[contract] = entry
                holding["iv_cache"] = cache
            incoming.pop("a_share", None)
            content = json.dumps(incoming, ensure_ascii=False, indent=2) + "\n"
            if "a_share" in current:
                incoming["a_share"] = current["a_share"]
            write_private(archive, content)
            write_private(manifest, json.dumps(incoming, ensure_ascii=False, indent=2) + "\n")
        print(archive)
    except (OSError, ValueError, TypeError, KeyError) as error:
        parser.exit(2, f"输入错误：{error}\n")


if __name__ == "__main__":
    main()
