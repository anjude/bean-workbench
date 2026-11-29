#!/usr/bin/env python3
"""绘制白板场景的区域、序号、绘制方向与图例。"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


COLORS = [
    (38, 103, 255, 225),
    (255, 105, 92, 225),
    (41, 167, 102, 225),
    (181, 100, 255, 225),
]
DIRECTIONS = {
    "left_to_right": "从左到右",
    "right_to_left": "从右到左",
    "top_to_bottom": "从上到下",
    "bottom_to_top": "从下到上",
}
FONT_CANDIDATES = [
    os.environ.get("SRT_WHITEBOARD_FONT", ""),
    "/System/Library/Fonts/Hiragino Sans GB.ttc",
    "/System/Library/Fonts/STHeiti Medium.ttc",
    "C:/Windows/Fonts/msyh.ttc",
    "C:/Windows/Fonts/simsun.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
]


def load_chinese_font(size: int) -> ImageFont.FreeTypeFont:
    for candidate in FONT_CANDIDATES:
        if candidate and Path(candidate).is_file():
            try:
                return ImageFont.truetype(candidate, size)
            except OSError:
                pass
    raise RuntimeError(
        "找不到可用的中文字体。设置 SRT_WHITEBOARD_FONT 指向本机中文字体文件后重试。"
    )


def arrow_head(end: tuple[int, int], direction: str) -> tuple[tuple[int, int], ...]:
    x, y = end
    if direction == "right_to_left":
        return ((x, y), (x + 13, y - 7), (x + 13, y + 7))
    if direction == "top_to_bottom":
        return ((x, y), (x - 7, y - 13), (x + 7, y - 13))
    if direction == "bottom_to_top":
        return ((x, y), (x - 7, y + 13), (x + 7, y + 13))
    return ((x, y), (x - 13, y - 7), (x - 13, y + 7))


def main(image_path: str, annotation_path: str, output_path: str) -> None:
    image = Image.open(image_path).convert("RGBA")
    data = json.loads(Path(annotation_path).read_text(encoding="utf-8"))
    canvas = data.get("canvas", {})
    if (canvas.get("width"), canvas.get("height")) != image.size:
        raise ValueError(f"canvas 尺寸 {canvas} 与图片尺寸 {image.size} 不一致")

    overlay = Image.new("RGBA", image.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    marker_font = load_chinese_font(16)
    legend_font = load_chinese_font(14)
    elements = data.get("elements", [])

    for index, element in enumerate(elements, start=1):
        region = element["region"]
        x, y = int(region["x"]), int(region["y"])
        width, height = int(region["width"]), int(region["height"])
        right, bottom = x + width, y + height
        if x < 0 or y < 0 or width <= 0 or height <= 0 or right > image.width or bottom > image.height:
            raise ValueError(f"区域 {element.get('label', index)} 超出画布边界")

        color = COLORS[(index - 1) % len(COLORS)]
        draw.rounded_rectangle(
            (x, y, right, bottom),
            radius=12,
            outline=color,
            width=4,
            fill=(*color[:3], 24),
        )
        draw.ellipse((x + 8, y + 8, x + 44, y + 44), fill=color)
        draw.text((x + 26, y + 25), str(index), anchor="mm", font=marker_font, fill="white")

        start = tuple(int(v) for v in element["handPath"]["start"])
        end = tuple(int(v) for v in element["handPath"]["end"])
        direction = element["reveal"]["direction"]
        draw.line((start, end), fill=color, width=4)
        draw.polygon(arrow_head(end, direction), fill=color)

    # 把标签放在图面上方，避免挤在相邻的小区域里或遮住主体。
    legend_height = min(image.height - 8, 20 + len(elements) * 38)
    for index, element in enumerate(elements, start=1):
        y = 20 + (index - 1) * 38
        if y + 32 > legend_height:
            break
        color = COLORS[(index - 1) % len(COLORS)]
        draw.rounded_rectangle(
            (20, y, min(image.width - 20, 380), y + 32),
            radius=6,
            fill=(255, 255, 255, 232),
            outline=color,
            width=2,
        )
        direction = DIRECTIONS.get(element["reveal"]["direction"], element["reveal"]["direction"])
        label = f"{index}. {element['label']}（{direction}）"
        draw.text((30, y + 5), label, font=legend_font, fill=color)

    result = Image.alpha_composite(image, overlay).convert("RGB")
    target = Path(output_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    result.save(target, quality=95)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit("用法：render_annotation_preview.py <图片> <标注.json> <输出图片>")
    main(*sys.argv[1:4])
