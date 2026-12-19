#!/usr/bin/env python3
"""使用本机 Z-Image Turbo 生成竖版预览图。"""
import argparse
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
CLI = ROOT / '.agents/local-config/models/xhs-image-venv/bin/mflux-generate-z-image-turbo'
MODEL = ROOT / '.agents/local-config/models/z-image-turbo-q4'


def main():
    p = argparse.ArgumentParser(description='用本机 Z-Image Turbo 生成图片，默认轻量预览')
    p.add_argument('--prompt', required=True, help='画面描述')
    p.add_argument('--output', type=Path, required=True, help='输出图片路径')
    p.add_argument('--width', type=int, default=512)
    p.add_argument('--height', type=int, default=768)
    p.add_argument('--steps', type=int, default=6)
    p.add_argument('--seed', type=int, default=1205)
    args = p.parse_args()
    if not CLI.is_file() or not MODEL.is_dir():
        p.error('本机模型或运行环境不存在，请先安装 Z-Image Turbo 和 MFLUX')
    if args.output.exists():
        p.error(f'输出文件已存在：{args.output}')
    args.output.parent.mkdir(parents=True, exist_ok=True)
    cmd = [str(CLI), '--model', str(MODEL), '--base-model', 'z-image-turbo', '--prompt', args.prompt,
           '--width', str(args.width), '--height', str(args.height), '--steps', str(args.steps),
           '--seed', str(args.seed), '--low-ram', '--make-conf', '--output', str(args.output.resolve())]
    return subprocess.run(cmd, cwd=ROOT).returncode


if __name__ == '__main__':
    sys.exit(main())
