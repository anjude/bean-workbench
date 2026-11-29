#!/usr/bin/env python3
"""采集单篇小红书笔记中 MediaCrawler 能正常读取的图文与评论样本。"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import socket
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from urllib.parse import parse_qs, urlparse


ROOT = Path(__file__).resolve().parent
CRAWLER = ROOT / "MediaCrawler"
DATA_ROOT = ROOT / "data" / "runs"
CDP_HOST = "127.0.0.1"
CDP_PORT = 9222
STOP_MARKERS = (
    "IPBlockError",
    "PlatformAccessError",
    "access restricted",
    "login failed",
    "login required",
    "captcha",
    "验证码",
    "访问受限",
    "账号异常",
    "登录失败",
    "风控",
)


def note_id_from_url(url: str) -> str:
    parsed = urlparse(url)
    if parsed.scheme not in {"http", "https"} or parsed.hostname not in {
        "www.xiaohongshu.com",
        "xiaohongshu.com",
    }:
        raise ValueError("请提供 xiaohongshu.com 的笔记链接")
    match = re.search(r"/explore/([A-Za-z0-9]+)", parsed.path)
    if not match:
        raise ValueError("链接中没有可识别的笔记 ID")
    query = parse_qs(parsed.query)
    if not query.get("xsec_token") or not query.get("xsec_source"):
        raise ValueError("链接缺少平台提供的访问参数；请从笔记分享入口重新复制链接")
    return match.group(1)


def safe_note(note: dict) -> dict:
    return {
        key: note.get(key)
        for key in (
            "note_id",
            "type",
            "title",
            "desc",
            "time",
            "last_update_time",
            "liked_count",
            "collected_count",
            "comment_count",
            "share_count",
            "image_list",
            "tag_list",
        )
        if note.get(key) is not None
    }


def safe_comment(comment: dict) -> dict:
    return {
        key: comment.get(key)
        for key in (
            "content",
            "create_time",
            "like_count",
            "sub_comment_count",
            "parent_comment_id",
            "pictures",
        )
        if comment.get(key) is not None
    }


def read_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line))
    return rows


def read_latest_jsonl(directory: Path, name: str) -> list[dict]:
    files = sorted(directory.glob(f"detail_{name}_*.jsonl"))
    rows: list[dict] = []
    for path in files:
        rows.extend(read_jsonl(path))
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(
        description="为内容形式学习整理单篇小红书笔记及其可访问评论。"
    )
    parser.add_argument("url", help="从小红书分享菜单复制的单篇笔记链接")
    parser.add_argument(
        "--max-comments",
        type=int,
        default=200,
        help="一级评论上限（默认 200）；平台实际可访问数量可能更少",
    )
    parser.add_argument(
        "--no-replies", action="store_true", help="不采集二级回复"
    )
    parser.add_argument(
        "--no-images", action="store_true", help="不下载笔记配图"
    )
    args = parser.parse_args()

    if not CRAWLER.is_dir():
        parser.error("MediaCrawler 子模块不存在；先按 tools/xhs-research/README.md 初始化")
    if args.max_comments < 1 or args.max_comments > 1000:
        parser.error("--max-comments 范围为 1 到 1000")
    try:
        note_id = note_id_from_url(args.url)
    except ValueError as exc:
        parser.error(str(exc))

    with socket.socket() as cdp_socket:
        cdp_socket.settimeout(1)
        if cdp_socket.connect_ex((CDP_HOST, CDP_PORT)) != 0:
            print(
                "当前 Chrome 未开放 MediaCrawler 所需的 CDP 端口 9222。"
                "请先按 MediaCrawler 的 CDP 指南，在 Chrome 中启用远程调试并确认页面显示 Server running at: 127.0.0.1:9222；"
                "脚本不会替你修改浏览器调试设置。",
                file=sys.stderr,
            )
            return 2

    run_id = f"{datetime.now().astimezone().strftime('%Y%m%d-%H%M%S')}_{note_id}"
    output_dir = DATA_ROOT / run_id
    output_dir.mkdir(parents=True, exist_ok=False)
    crawler_output = output_dir / "crawler-output"

    command = [
        "uv",
        "run",
        "main.py",
        "--platform",
        "xhs",
        "--lt",
        "qrcode",
        "--type",
        "detail",
        "--specified_id",
        args.url,
        "--get_comment",
        "true",
        "--get_sub_comment",
        str(not args.no_replies).lower(),
        "--get_media",
        str(not args.no_images).lower(),
        "--max_comments_count_singlenotes",
        str(args.max_comments),
        "--crawler_max_notes_count",
        "1",
        "--max_concurrency_num",
        "1",
        "--save_data_option",
        "jsonl",
        "--save_data_path",
        str(crawler_output),
        "--enable_ip_proxy",
        "false",
        "--headless",
        "false",
    ]

    try:
        completed = subprocess.run(
            command,
            cwd=CRAWLER,
            text=True,
            encoding="utf-8",
            errors="replace",
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            check=False,
            timeout=900,
        )
    except FileNotFoundError:
        print("找不到 uv。请先安装 uv，并按 MediaCrawler README 准备依赖。", file=sys.stderr)
        return 2
    except subprocess.TimeoutExpired:
        shutil.rmtree(crawler_output / "xhs" / "jsonl", ignore_errors=True)
        (output_dir / "status.json").write_text(
            json.dumps(
                {
                    "source": f"https://www.xiaohongshu.com/explore/{note_id}",
                    "status": "stopped_after_15_minute_timeout",
                },
                ensure_ascii=False,
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
        print(f"运行超过 15 分钟，已停止并清理原始评论文件。状态记录：{output_dir / 'status.json'}", file=sys.stderr)
        return 5

    log = completed.stdout or ""
    restricted = any(marker.casefold() in log.casefold() for marker in STOP_MARKERS)
    raw_dir = crawler_output / "xhs" / "jsonl"
    try:
        contents = read_latest_jsonl(raw_dir, "contents")
        comments = read_latest_jsonl(raw_dir, "comments")
    except (OSError, json.JSONDecodeError) as exc:
        shutil.rmtree(raw_dir, ignore_errors=True)
        (output_dir / "status.json").write_text(
            json.dumps(
                {
                    "source": f"https://www.xiaohongshu.com/explore/{note_id}",
                    "status": "could_not_parse_crawler_output",
                    "error": str(exc),
                },
                ensure_ascii=False,
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
        print(f"采集结果无法解析；已删除上游原始数据。状态记录：{output_dir / 'status.json'}", file=sys.stderr)
        return 4

    if restricted:
        shutil.rmtree(raw_dir, ignore_errors=True)
        (output_dir / "status.json").write_text(
            json.dumps(
                {
                    "source": f"https://www.xiaohongshu.com/explore/{note_id}",
                    "status": "stopped_for_login_or_access_restriction",
                    "exit_code": completed.returncode,
                },
                ensure_ascii=False,
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
        print("小红书要求登录、验证或限制访问；已停止，本轮未保存抓取数据。")
        print(f"状态记录：{output_dir / 'status.json'}")
        return 3

    result = {
        "source": f"https://www.xiaohongshu.com/explore/{note_id}",
        "collected_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "scope": {
            "max_first_level_comments": args.max_comments,
            "include_replies": not args.no_replies,
            "download_images": not args.no_images,
            "completeness": "当前账号与平台本轮允许读取的范围；不保证覆盖全部评论",
        },
        "note": safe_note(contents[0]) if contents else None,
        "comments": [safe_comment(item) for item in comments],
        "crawler_exit_code": completed.returncode,
    }
    (output_dir / "study.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    # 删除上游原始 JSONL，其中含令牌、用户标识及昵称字段；保留脱敏后的学习样本和图片。
    shutil.rmtree(raw_dir, ignore_errors=True)
    if completed.returncode != 0:
        print("MediaCrawler 返回错误；已保存本轮能取得的脱敏结果供检查。", file=sys.stderr)
    print(f"已保存：{output_dir / 'study.json'}")
    print(f"笔记记录：{len(contents)}；评论/回复记录：{len(comments)}")
    if not contents:
        print("没有取得笔记正文；请确认链接、正常登录状态和访问权限。", file=sys.stderr)
        return 1
    return completed.returncode


if __name__ == "__main__":
    raise SystemExit(main())
