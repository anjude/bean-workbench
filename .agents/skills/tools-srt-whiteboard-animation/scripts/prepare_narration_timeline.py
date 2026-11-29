#!/usr/bin/env python3
"""拼接逐幕 TTS、强制对齐并写出同步 SRT。"""
from __future__ import annotations

import json
import argparse
import re
import subprocess
import wave
from pathlib import Path

from workbench_source_collector.transcribe import _align_cues, download_model, verify_model

ALIGNER_MODEL = "qwen3-forced-aligner-0.6b-8bit"


def read_srt(path: Path):
    cues = []
    for block in path.read_text(encoding="utf-8-sig").strip().split("\n\n"):
        lines = block.splitlines()
        if len(lines) >= 3 and "-->" in lines[1]:
            cues.append("".join(lines[2:]).strip())
    return cues


def stamp(seconds: float) -> str:
    ms = max(0, round(seconds * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def split_coarse(text: str, start: float, end: float):
    """强制对齐不可用时，按标点与字数均分作为显式降级。"""
    pieces = re.findall(r"[^，。！？；、,.!?;]+[，。！？；、,.!?;]?", text)
    chunks = []
    for piece in pieces:
        piece = piece.strip()
        while len(piece) > 24:
            chunks.append(piece[:24])
            piece = piece[24:]
        if piece:
            chunks.append(piece)
    total = sum(max(1, len(x)) for x in chunks)
    cursor = start
    out = []
    for text_chunk in chunks:
        next_cursor = cursor + (end - start) * max(1, len(text_chunk)) / total
        out.append({"start": cursor, "end": next_cursor, "text": text_chunk})
        cursor = next_cursor
    return out


def main():
    parser = argparse.ArgumentParser(description="拼接 TTS 分段、对齐字幕并生成音画时间轴")
    parser.add_argument("--source-srt", required=True, type=Path, help="旁白原文 SRT")
    parser.add_argument("--whiteboard-dir", required=True, type=Path, help="逐幕白板 MP4 所在目录")
    parser.add_argument("--audio-dir", required=True, type=Path, help="TTS 分段 WAV 和 manifest.json 所在目录")
    parser.add_argument("--output-srt", type=Path, help="同步字幕输出路径；默认写入白板目录")
    parser.add_argument("--aligner-model", default=ALIGNER_MODEL, help="本机强制对齐模型 ID")
    args = parser.parse_args()
    whiteboard_dir = args.whiteboard_dir.expanduser().resolve()
    audio_dir = args.audio_dir.expanduser().resolve()
    source_srt = args.source_srt.expanduser().resolve()
    master = audio_dir / "配音总轨.wav"
    sync_srt = args.output_srt.expanduser().resolve() if args.output_srt else whiteboard_dir / "旁白字幕-同步.srt"
    manifest_data = json.loads((audio_dir / "manifest.json").read_text(encoding="utf-8"))
    manifest = manifest_data.get("clips", manifest_data) if isinstance(manifest_data, dict) else manifest_data
    texts = read_srt(source_srt)
    if len(texts) != len(manifest):
        raise RuntimeError(f"字幕 {len(texts)} 段，配音 {len(manifest)} 段，数量不符")
    with_silence = []
    sample_rate = None
    total_frames = 0
    scenes = []
    for i, (item, text) in enumerate(zip(manifest, texts), 1):
        if item.get("text") and item["text"] != text:
            raise RuntimeError(f"第 {i} 段的 SRT 与已生成配音不一致；请重新生成该段配音")
        path = audio_dir / item["audio"]
        with wave.open(str(path), "rb") as wav:
            if wav.getnchannels() != 1 or wav.getsampwidth() != 2:
                raise RuntimeError(f"音频格式不符: {path}")
            if sample_rate is None:
                sample_rate = wav.getframerate()
            if wav.getframerate() != sample_rate:
                raise RuntimeError("各段音频采样率不一致")
            frames = wav.readframes(wav.getnframes())
        duration = len(frames) / (sample_rate * 2)
        candidates = list(whiteboard_dir.glob(f"scene-{i:02d}-*-whiteboard.mp4"))
        if len(candidates) != 1:
            raise RuntimeError(f"第 {i} 幕视频定位异常: {candidates}")
        video_duration = float(subprocess.check_output([
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "default=nw=1:nk=1", str(candidates[0])
        ], text=True).strip())
        target = max(duration + 0.8, 20.2)
        start = total_frames / sample_rate
        audio_frames = len(frames) // 2
        pad_frames = max(0, round(target * sample_rate) - audio_frames)
        with_silence.append(frames + b"\0\0" * pad_frames)
        total_frames += audio_frames + pad_frames
        scenes.append({
            "scene": i, "video": str(candidates[0]), "source_duration": video_duration,
            "voice_duration": duration, "target_duration": (audio_frames + pad_frames) / sample_rate,
            "offset": start, "text": text,
        })
    audio_dir.mkdir(exist_ok=True)
    with wave.open(str(master), "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(sample_rate)
        wav.writeframes(b"".join(with_silence))
    cues = [{"start": s["offset"], "end": s["offset"] + s["voice_duration"], "text": s["text"]} for s in scenes]
    if not verify_model(args.aligner_model):
        print("本机强制对齐模型未就绪，按固定 revision 下载并核验。", flush=True)
        download_model(args.aligner_model)
    aligned, quality, options = _align_cues(master, cues, "Chinese", aligner_id=args.aligner_model)
    if quality == "word_aligned":
        output_cues = aligned
    else:
        output_cues = []
        for cue in cues:
            output_cues.extend(split_coarse(cue["text"], cue["start"], cue["end"]))
    lines = []
    for i, cue in enumerate(output_cues, 1):
        lines.extend([str(i), f"{stamp(cue['start'])} --> {stamp(cue['end'])}", cue["text"], ""])
    sync_srt.parent.mkdir(parents=True, exist_ok=True)
    sync_srt.write_text("\n".join(lines), encoding="utf-8")
    (audio_dir / "timeline.json").write_text(json.dumps({
        "timestamp_quality": quality,
        "alignment_options": options,
        "sample_rate": sample_rate,
        "duration_seconds": total_frames / sample_rate,
        "scenes": scenes,
        "captions": output_cues,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"同步字幕 {len(output_cues)} 条；时间戳质量={quality}；总时长={total_frames/sample_rate:.2f}s；输出={sync_srt}")


if __name__ == "__main__":
    main()
