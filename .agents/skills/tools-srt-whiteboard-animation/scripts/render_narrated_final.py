#!/usr/bin/env python3
"""给白板动画压制同步字幕并混入本机生成的旁白。"""
import json
import argparse
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FONT_CANDIDATES = [
    "/System/Library/Fonts/Hiragino Sans GB.ttc",
    "/System/Library/Fonts/PingFang.ttc",
    "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
    "C:/Windows/Fonts/msyh.ttc",
]


def run(args):
    subprocess.run(args, check=True)


def wrap_pixels(text, font, max_width):
    lines, current = [], ""
    for char in text:
        candidate = current + char
        if current and font.getlength(candidate) > max_width:
            lines.append(current)
            current = char
        else:
            current = candidate
    if current:
        lines.append(current)
    for index in range(len(lines) - 1, 0, -1):
        while len(lines[index - 1]) > 1:
            previous_width = font.getlength(lines[index - 1])
            current_width = font.getlength(lines[index])
            moved_width = font.getlength(lines[index - 1][-1] + lines[index])
            if previous_width <= current_width + font.size or moved_width > max_width:
                break
            lines[index] = lines[index - 1][-1] + lines[index]
            lines[index - 1] = lines[index - 1][:-1]
    return lines or [""]


def caption_image(text, target, font_path, font_size):
    font = ImageFont.truetype(font_path, font_size)
    lines = wrap_pixels(text, font, 900)
    if len(lines) > 2:
        font = ImageFont.truetype(font_path, max(22, font_size - 3))
        lines = wrap_pixels(text, font, 900)
    line_heights = [font.getbbox(line)[3] - font.getbbox(line)[1] for line in lines]
    line_gap = 5
    widths = [font.getlength(line) for line in lines]
    box_w = min(980, max(220, max(widths) + 74))
    box_h = sum(line_heights) + line_gap * (len(lines) - 1) + 26
    x0 = (1080 - box_w) / 2
    y0 = 600 - box_h - 18
    image = Image.new("RGBA", (1080, 600), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((x0, y0 + 2, x0 + box_w, y0 + box_h + 2), radius=13,
                           fill=(20, 25, 28, 54))
    draw.rounded_rectangle((x0, y0, x0 + box_w, y0 + box_h), radius=13,
                           fill=(30, 35, 36, 190), outline=(255, 250, 238, 46), width=1)
    draw.rounded_rectangle((x0 + 12, y0 + 13, x0 + 15, y0 + box_h - 13), radius=2,
                           fill=(204, 158, 99, 235))
    y = y0 + 13
    for line, line_h in zip(lines, line_heights):
        width = font.getlength(line)
        x = (1080 - width) / 2
        draw.text((x, y), line, font=font, fill=(250, 247, 239, 255))
        y += line_h + line_gap
    image.save(target)


def main():
    parser = argparse.ArgumentParser(description="压制同步字幕并把旁白混入白板动画最终 MP4")
    parser.add_argument("--whiteboard-dir", required=True, type=Path, help="逐幕白板 MP4 和同步 SRT 所在目录")
    parser.add_argument("--audio-dir", required=True, type=Path, help="配音总轨和 timeline.json 所在目录")
    parser.add_argument("--output", required=True, type=Path, help="最终 MP4 输出路径")
    parser.add_argument("--srt", type=Path, help="同步 SRT；默认读取白板目录中的 旁白字幕-同步.srt")
    parser.add_argument("--work-dir", type=Path, help="临时渲染目录；默认写入音频目录/render")
    parser.add_argument("--font-file", help="中文字体文件；未指定时按系统常见字体路径查找")
    parser.add_argument("--font-size", type=int, default=28, help="字幕字号，默认 28 像素（1080x600 画布）")
    args = parser.parse_args()
    whiteboard_dir = args.whiteboard_dir.expanduser().resolve()
    audio_dir = args.audio_dir.expanduser().resolve()
    output = args.output.expanduser().resolve()
    srt = args.srt.expanduser().resolve() if args.srt else whiteboard_dir / "旁白字幕-同步.srt"
    work = args.work_dir.expanduser().resolve() if args.work_dir else audio_dir / "render"
    timeline_path = audio_dir / "timeline.json"
    if not timeline_path.is_file() or not srt.is_file():
        raise SystemExit("找不到 timeline.json 或同步字幕 SRT；请先运行 prepare_narration_timeline.py")
    font_path = args.font_file or next((p for p in FONT_CANDIDATES if Path(p).is_file()), None)
    if not font_path:
        raise SystemExit("找不到中文字体；请用 --font-file 指定字体文件")
    timeline = json.loads(timeline_path.read_text(encoding="utf-8"))
    captions_dir = work / "captions"
    parts_dir = work / "scenes"
    output.parent.mkdir(parents=True, exist_ok=True)
    work.mkdir(parents=True, exist_ok=True)
    captions_dir.mkdir(parents=True, exist_ok=True)
    parts_dir.mkdir(parents=True, exist_ok=True)
    all_captions = timeline["captions"]
    concat_paths = []

    for scene in timeline["scenes"]:
        index = scene["scene"]
        offset = scene["offset"]
        duration = scene["target_duration"]
        source_duration = scene["source_duration"]
        local_captions = [
            c for c in all_captions
            if c["start"] < offset + duration and c["end"] > offset
        ]
        command = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", scene["video"]]
        caption_inputs = []
        for n, caption in enumerate(local_captions, 1):
            image_path = captions_dir / ("scene-%02d-caption-%02d.png" % (index, n))
            caption_image(caption["text"], image_path, font_path, args.font_size)
            command += ["-i", str(image_path)]
            local_start = max(0.0, caption["start"] - offset)
            local_end = min(duration, caption["end"] - offset)
            caption_inputs.append((n, local_start, local_end))

        factor = duration / source_duration
        graph = [
            "[0:v]setpts=PTS*%.9f,fps=60,tpad=stop_mode=clone:stop_duration=1,trim=duration=%.6f,setpts=PTS-STARTPTS[base]"
            % (factor, duration)
        ]
        previous = "base"
        for n, start, end in caption_inputs:
            out_label = "v%d" % n
            graph.append(
                "[%s][%d:v]overlay=0:0:enable='between(t,%.3f,%.3f)':eof_action=repeat[%s]"
                % (previous, n, start, end, out_label)
            )
            previous = out_label
        if caption_inputs:
            graph.append("[%s]format=yuv420p[outv]" % previous)
            output_label = "[outv]"
        else:
            graph.append("[base]format=yuv420p[outv]")
            output_label = "[outv]"
        part = parts_dir / ("scene-%02d.mp4" % index)
        command += [
            "-filter_complex", ";".join(graph), "-map", output_label,
            "-an", "-t", "%.6f" % duration, "-r", "60",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(part)
        ]
        print("渲染第 %02d 幕，字幕 %d 条，时长 %.2f 秒" % (index, len(caption_inputs), duration), flush=True)
        run(command)
        concat_paths.append(part)

    concat_file = work / "concat.txt"
    concat_file.write_text("".join("file '%s'\n" % p.resolve() for p in concat_paths), encoding="utf-8")
    video_only = work / "video-captioned.mp4"
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0",
         "-i", str(concat_file), "-c", "copy", "-an", str(video_only)])
    total_duration = timeline["duration_seconds"]
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(video_only),
         "-i", str(audio_dir / "配音总轨.wav"), "-i", str(srt),
         "-map", "0:v:0", "-map", "1:a:0", "-map", "2:s:0",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-c:s", "mov_text",
         "-t", "%.6f" % total_duration, "-movflags", "+faststart", str(output)])
    print("完成:", output, flush=True)


if __name__ == "__main__":
    main()
