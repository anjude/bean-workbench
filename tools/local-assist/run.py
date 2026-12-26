import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
TASKS = {
    "prototype": "按要求生成单文件交互原型，内联 CSS 和 JS，使用原生按钮，支持键盘操作。",
    "poster": "按要求生成单文件中文海报，内联 CSS，禁止脚本、SVG、外链和外部字体，保留全部指定文案。用不超过 1500 字符的简洁 HTML，必须有 html、style、body 和结束标签。",
    "illustration": "",
}


def validate(stage, answer):
    answer = re.sub(r'^\x60{3}(?:json|html)?\s*|\s*\x60{3}$', '', answer.strip()).strip()
    lower = answer.lower()
    required = ['<html', '<style', '<body', '</html>']
    if stage == 'prototype':
        required += ['<button', '<script']
    elif re.search(r'<script|\son\w+\s*=', lower):
        raise ValueError('海报含脚本')
    if not all(marker in lower for marker in required) or re.search(
            r'https?:|<iframe|<object|<embed|@import|fetch\s*\(', lower):
        raise ValueError('HTML 不完整或引用外部资源')
    return answer


def run(args):
    if args.off:
        return 'original'
    config = json.loads(args.manifest.read_text())
    if config['enabled'] is not True:
        return 'original'
    mode = config['stages'].get(args.stage, 'off')
    if mode not in ('shadow', 'draft'):
        return 'original'
    source = args.input.read_text()
    if not source.strip() or len(source) > 12000 or args.output.exists():
        raise ValueError('输入为空、过长或目标已存在')
    timeout = int(config['timeout'])
    if not 1 <= timeout <= 600:
        raise ValueError('超时设置无效')
    if args.stage == 'illustration':
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            png = Path(tmp) / 'preview.png'
            subprocess.run([sys.executable, HERE.parent/'local-image/generate.py',
                            '--prompt', source, '--output', png], check=True,
                           timeout=timeout, capture_output=True)
            data = png.read_bytes()
            if not data.startswith(b'\x89PNG\r\n\x1a\n'):
                raise ValueError('图片格式错误')
    else:
        prompt = TASKS[args.stage] + '只输出成品，不解释，不用 Markdown。以下为输入资料。\n' + source
        result = subprocess.run(['uv','run','--offline','--no-project','--python','3.12',
                                 '--with','mlx-lm==0.32.2','python', HERE/'infer.py'],
                                input=prompt, text=True, capture_output=True, check=True,
                                env=dict(os.environ, HF_HUB_OFFLINE='1'), timeout=timeout)
        response = json.loads(result.stdout)
        print('MLX peak MB', response['peak_mb'], file=sys.stderr)
        data = validate(args.stage, response['answer']).encode()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open('xb') as out:
        out.write(data)
    return mode


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('stage', choices=TASKS)
    parser.add_argument('input', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--manifest', type=Path, default=HERE/'manifest.json')
    parser.add_argument('--off', action='store_true')
    start = time.monotonic()
    try:
        status = run(parser.parse_args())
    except Exception as error:
        print('original', type(error).__name__, file=sys.stderr)
        sys.exit(2)
    print(status, round(time.monotonic()-start, 2), 's')
    sys.exit(0 if status == 'draft' else 2)
