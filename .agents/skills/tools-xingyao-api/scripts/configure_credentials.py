#!/usr/bin/env python3
"""Securely save AmazingData credentials to the workbench's ignored local config."""

from __future__ import annotations

import getpass
import json
import os
from pathlib import Path
import sys


WORKBENCH_ROOT = Path(__file__).resolve().parents[4]
CONFIG_DIR = WORKBENCH_ROOT / ".agents" / "local-config" / "xingyao"
CONFIG_FILE = CONFIG_DIR / "ad-api.json"
DEFAULT_HOST = "140.206.44.235"
DEFAULT_PORT = "8600"


def main() -> int:
    if not sys.stdin.isatty():
        print("请在本机终端以交互方式运行，避免密码进入命令历史或聊天记录。", file=sys.stderr)
        return 2

    CONFIG_DIR.mkdir(parents=True, exist_ok=True, mode=0o700)
    CONFIG_DIR.chmod(0o700)
    if CONFIG_FILE.exists():
        answer = input("本地已有星耀数智凭证；是否覆盖？[y/N] ").strip().lower()
        if answer != "y":
            print("未修改凭证文件。")
            return 0

    username = getpass.getpass("星耀数智账号（输入不回显）：").strip()
    if not username:
        print("账号不能为空。", file=sys.stderr)
        return 2

    password = getpass.getpass("星耀数智密码（输入不回显）：")
    if not password:
        print("密码不能为空。", file=sys.stderr)
        return 2
    confirmation = getpass.getpass("再次输入密码确认：")
    if password != confirmation:
        print("两次密码不一致，没有保存。", file=sys.stderr)
        return 2

    host = input(f"服务器 IP [{DEFAULT_HOST}]: ").strip() or DEFAULT_HOST
    port_text = input(f"服务器端口 [{DEFAULT_PORT}]: ").strip() or DEFAULT_PORT
    try:
        port = int(port_text)
        if not 1 <= port <= 65535:
            raise ValueError
    except ValueError:
        print("端口必须是 1 到 65535 之间的整数。", file=sys.stderr)
        return 2

    payload = {
        "AD_USERNAME": username,
        "AD_PASSWORD": password,
        "AD_HOST": host,
        "AD_PORT": port,
    }
    temporary = CONFIG_FILE.with_suffix(".json.tmp")
    temporary.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
    temporary.chmod(0o600)
    os.replace(temporary, CONFIG_FILE)
    CONFIG_FILE.chmod(0o600)
    print(f"凭证已保存到私有配置文件（权限 600）：{CONFIG_FILE}")
    print("文件内容未显示；请不要把文件内容粘贴到聊天或提交到 Git。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
