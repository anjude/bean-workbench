#!/usr/bin/env python3
"""把 beannote 分页稿和素材制作成小红书图文体验包。"""
import argparse
import html
import json
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[4]
MODEL = ROOT / 'tools/local-image/generate.py'
FONT = '/System/Library/Fonts/STHeiti Medium.ttc'
W, H = 1080, 1440


def parse_pages(path):
    text = path.read_text(encoding='utf-8')
    matches = list(re.finditer(r'^## 第\s*(\d+)\s*页[^\n]*\n', text, re.M))
    if not matches:
        raise ValueError('未找到「## 第 N 页」分页标题')
    pages = []
    for i, match in enumerate(matches):
        num = int(match.group(1))
        if num != i + 1:
            raise ValueError(f'分页页码不连续：预期第 {i + 1} 页，实际第 {num} 页')
        content = text[match.end():matches[i + 1].start() if i + 1 < len(matches) else len(text)]
        content = re.split(r'^##\s+', content, maxsplit=1, flags=re.M)[0]
        lines = content.strip().splitlines()
        title, body, art = [], [], ''
        for line in lines:
            line = line.strip()
            if line.startswith('画面：'):
                art = line.removeprefix('画面：').strip()
                break
            bold = re.fullmatch(r'\*\*(.+?)\*\*', line)
            if bold and not body:
                title.append(bold.group(1))
            elif line:
                body.append(line.replace('**', ''))
        if not title:
            raise ValueError(f'第 {num} 页缺少加粗标题')
        pages.append({'number': num, 'title': title, 'body': body, 'art': art})
    return pages


def wrap(draw, text, font, width):
    lines = []
    for paragraph in text.splitlines():
        line = ''
        for c in paragraph:
            trial = line + c
            if line and draw.textlength(trial, font=font) > width:
                lines.append(line)
                line = c.lstrip()
            else:
                line = trial
        lines.append(line)
    return lines


def draw_page(page, image, target, total, generated=False):
    im = Image.new('RGB', (W, H), '#f8f4e9')
    d = ImageDraw.Draw(im)
    ink, green, muted = '#242b29', '#ba5d3d', '#585e57'
    accents = ['#cf6c4e', '#768f6a', '#cc8357', '#718da1', '#bd765d', '#768f6a']
    accent = accents[(page['number'] - 1) % len(accents)]
    d.rounded_rectangle((78, 54, 153, 95), radius=14, fill=accent)
    d.text((95, 60), f"{page['number']:02d}", font=ImageFont.truetype(FONT, 24), fill='#fffaf1')
    d.text((172, 59), '豆小匠的笔记  /  图文分享', font=ImageFont.truetype(FONT, 27), fill='#777a6b')
    d.line((80, 122, 1000, 122), fill='#e2d4c4', width=2)
    d.ellipse((963, 62, 975, 74), fill=accent)
    d.ellipse((984, 62, 996, 74), fill='#e3c5a2')
    title_font = ImageFont.truetype(FONT, 68 if page['number'] == 1 else 58)
    body_font = ImageFont.truetype(FONT, 34)
    y = 165
    for n, title in enumerate(page['title']):
        for line in wrap(d, title, title_font, 920):
            d.text((80, y), line, font=title_font, fill=ink if n == 0 else green)
            y += 88 if page['number'] == 1 else 76
    y += 27
    body_lines = sum(len(wrap(d, paragraph, body_font, 850)) for paragraph in page['body'])
    body_height = body_lines * 52 + len(page['body']) * 8
    if body_height:
        d.rounded_rectangle((65, y - 10, 1015, y + body_height + 10), radius=18, fill='#eee9d9' if page['number'] % 2 == 0 else '#f4e6d5')
    for paragraph in page['body']:
        for line in wrap(d, paragraph, body_font, 850):
            d.text((95, y), line, font=body_font, fill=muted)
            y += 52
        y += 8
    image_top = max(570, y + 38)
    bottom = 1300
    if y > 1180 or (image and bottom - image_top < 245):
        raise ValueError(f"第 {page['number']} 页文字过长，请调整分页后重试")
    if image:
        with Image.open(image) as raw:
            src = ImageOps.exif_transpose(raw).convert('RGB')
            if generated:
                bg = Image.new('RGB', src.size, src.getpixel((0, 0)))
                mask = ImageChops.difference(src, bg).convert('L').point(lambda x: 255 if x > 55 else 0)
                bounds = mask.getbbox()
                if bounds:
                    pad = 45
                    left, top, right, bottom_edge = bounds
                    src = src.crop((max(0, left-pad), max(0, top-pad), min(src.width, right+pad), min(src.height, bottom_edge+pad)))
            fitted = ImageOps.contain(src, (920, bottom - image_top), Image.Resampling.LANCZOS)
            im.paste(fitted, ((W - fitted.width) // 2, image_top + (bottom-image_top-fitted.height)//2))
    d = ImageDraw.Draw(im)
    d.line((80, 1340, 1000, 1340), fill='#c5cbb8', width=2)
    d.text((80, 1362), f"{page['number']:02d} / {total:02d}", font=ImageFont.truetype(FONT, 24), fill='#8a9080')
    im.save(target, optimize=True)


def run(args):
    pages_path = args.pages.resolve()
    assets_path = args.assets.resolve()
    config = json.loads(assets_path.read_text(encoding='utf-8'))
    pages = parse_pages(pages_path)
    valid = {str(p['number']) for p in pages}
    if not isinstance(config, dict) or set(config) - valid:
        raise ValueError('素材配置含无效页码')
    for page in pages:
        item = config.get(str(page['number']), {})
        if not isinstance(item, dict) or set(item) - {'image', 'prompt', 'illustration'} or (item.get('image') and item.get('prompt')):
            raise ValueError(f"第 {page['number']} 页素材配置无效，image 和 prompt 只能选一个")
        if item.get('image') and not (assets_path.parent / item['image']).resolve().is_file():
            raise ValueError(f"第 {page['number']} 页素材不存在：{item['image']}")
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=False)
    art_dir = output / '素材'
    art_dir.mkdir()
    pics = output / '图片'
    pics.mkdir()
    print(f'输出目录：{output}', flush=True)
    for page in pages:
        n = page['number']
        item = config.get(str(n), {})
        image = None
        if item.get('image'):
            image = (assets_path.parent / item['image']).resolve()
        elif item.get('prompt'):
            image = art_dir / f'{n:02d}.png'
            print(f'正在生成第 {n} 页插画', flush=True)
            subprocess.run([sys.executable, str(MODEL), '--prompt', item['prompt'], '--seed', str(1200+n), '--output', str(image)], cwd=ROOT, check=True)
        target = pics / f'{n:02d}.png'
        draw_page(page, image, target, len(pages), generated=bool(item.get('prompt') or item.get('illustration')))
        print(f'已完成第 {n}/{len(pages)} 页', flush=True)
    topic = pages_path.parent.parent
    for name in ('发布稿_小红书.md', '置顶留言_小红书.md'):
        source = topic / name
        if source.is_file():
            shutil.copy2(source, output / name)
    shutil.copy2(pages_path, output / '分页文案.md')
    shutil.copy2(assets_path, output / '素材配置.json')
    cards = ''.join(f'<figure><img src="图片/{p["number"]:02d}.png" alt="第 {p["number"]} 页"><figcaption>第 {p["number"]} 页</figcaption></figure>' for p in pages)
    (output / '预览.html').write_text('<!doctype html><html lang="zh"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>小红书图文体验稿</title><style>body{font-family:system-ui;background:#edece7;margin:24px;color:#26312a}main{display:flex;flex-wrap:wrap;gap:20px}figure{margin:0;width:min(360px,100%)}img{width:100%;box-shadow:0 4px 20px #0002}figcaption{padding:8px}</style><h1>小红书图文体验稿</h1><main>'+cards+'</main></html>', encoding='utf-8')
    with zipfile.ZipFile(output / '图文体验包.zip', 'w', zipfile.ZIP_DEFLATED) as z:
        for p in sorted(output.rglob('*')):
            if p.is_file() and p.name != '图文体验包.zip':
                z.write(p, p.relative_to(output))
    print(f'完成：{output / "预览.html"}\n图文包：{output / "图文体验包.zip"}', flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--pages', type=Path, required=True)
    p.add_argument('--assets', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    args = p.parse_args()
    try:
        run(args)
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        print(f'图文生成失败：{exc}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
