#!/usr/bin/env python3
"""本机 YuE2 音乐生成入口。"""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
STUDIO = ROOT / '.agents/local-config/yue2-studio'
CACHE = Path(os.environ.get('HR_MUSIC_MODEL_CACHE_DIR', ROOT / '.agents/local-config/models/music')).expanduser()
GEN = CACHE / 'yue2-3b-mlx/fa66d203dd56d7e033e05ee8b32269768984c4cc'
VAE = CACHE / 'yue2-vae/152733a19ad43aa67e367f9b5503ef8075bb5126'


def prepare():
    python = STUDIO / '.venv/bin/python'
    smoke = STUDIO / 'scripts/smoke.py'
    for path in (python, smoke, GEN / 'conversion.json', VAE / 'model.safetensors'):
        if not path.is_file():
            raise RuntimeError(f'缺少 {path}；按 tools/yue2/README.md 安装运行环境和模型')
    manifest = json.loads((GEN / 'conversion.json').read_text())
    names = list(manifest['files']) + ['conversion.json']
    clean = STUDIO / 'models/converted-clean'
    clean.mkdir(parents=True, exist_ok=True)
    for name in names:
        source = GEN / name
        target = clean / name
        if not source.is_file():
            raise RuntimeError(f'缺少模型文件 {source}；请使用 hr models download yue2-3b-mlx')
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists():
            if not os.path.samefile(source, target):
                raise RuntimeError(f'运行目录文件与模型缓存不一致：{target}')
        else:
            os.link(source, target)
    for name, destination in (('converted', clean), ('vae', VAE)):
        link = STUDIO / 'models' / name
        if link.is_symlink():
            current = link.resolve()
            if current == destination.resolve():
                continue
            if name == 'converted' and current == GEN.resolve():
                link.unlink()
            else:
                raise RuntimeError(f'请检查已有模型链接 {link} → {current}')
        elif link.exists():
            raise RuntimeError(f'模型路径已存在且不是软链接：{link}')
        link.symlink_to(destination.resolve(), target_is_directory=True)
    subprocess.run([sys.executable, str(ROOT / 'tools/yue2/fix-model-paths.py')], check=True)
    return python, smoke


def main():
    parser = argparse.ArgumentParser(description='检查 YuE2 环境或根据 JSON 请求生成音乐')
    sub = parser.add_subparsers(dest='action', required=True)
    sub.add_parser('check', help='准备干净的模型运行目录')
    gen = sub.add_parser('generate', help='生成音频')
    gen.add_argument('--request', type=Path, required=True, help='包含 style、lyrics 等字段的 JSON')
    gen.add_argument('--out', type=Path, required=True, help='新的输出目录')
    gen.add_argument('--preset', choices=('fast', 'quality'), default='fast')
    gen.add_argument('--memory-budget-gib', type=float, default=12)
    args = parser.parse_args()
    python, smoke = prepare()
    if args.action == 'check':
        print('运行目录已准备；模型内容将在生成时由 YuE2 完整校验。')
        return
    request = args.request.resolve()
    data = json.loads(request.read_text(encoding='utf-8'))
    if not data.get('style') or not data.get('lyrics'):
        raise RuntimeError('请求必须包含 style 和 lyrics')
    out = args.out.resolve()
    if out.exists():
        raise RuntimeError(f'输出目录已存在，请换一个路径：{out}')
    if not shutil.which('ffmpeg'):
        raise RuntimeError('未找到 ffmpeg')
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = [str(python), str(smoke), '--preset', args.preset, '--low-memory', 'on',
           '--memory-budget-gib', str(args.memory_budget_gib), '--example', str(request), '--out', str(out)]
    subprocess.run(cmd, cwd=STUDIO, check=True)
    flac = out / 'song/audio.flac'
    mp3 = out / 'audio.mp3'
    subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-n', '-i', str(flac),
                    '-codec:a', 'libmp3lame', '-q:a', '2', str(mp3)], check=True)
    print(f'音频：{mp3}', flush=True)


if __name__ == '__main__':
    try:
        main()
    except (RuntimeError, OSError, ValueError, KeyError, subprocess.CalledProcessError) as exc:
        print(f'音乐生成失败：{exc}', file=sys.stderr)
        sys.exit(1)
