#!/usr/bin/env python3
"""用本机 MLX-Audio 和 Qwen3-TTS 按 SRT 分幕生成中文旁白。"""
from __future__ import annotations

import argparse
import json
import wave
from pathlib import Path

import numpy as np
from mlx_audio.tts.utils import load_model
from workbench_source_collector.transcribe import download_model, model_path, resolve_model, verify_model

DEFAULT_MODEL = "qwen3-tts-12hz-1.7b-customvoice-8bit"


def read_srt(path: Path) -> list[dict]:
    cues = []
    for block in path.read_text(encoding="utf-8-sig").strip().split("\n\n"):
        lines = block.splitlines()
        if len(lines) < 3 or "-->" not in lines[1]:
            continue
        start, end = [part.strip() for part in lines[1].split("-->", 1)]
        text = "".join(lines[2:]).strip()
        if text:
            cues.append({"start": start, "end": end, "text": text})
    return cues


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default=DEFAULT_MODEL, type=Path, help="本机 TTS 模型 ID 或本地模型目录")
    parser.add_argument("--srt", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--limit", type=int, default=0, help="只生成前 N 段，用于试听")
    parser.add_argument("--speaker", help="Qwen3-TTS 预设音色；默认读取模型清单")
    parser.add_argument("--language", help="语音语言；默认读取模型清单")
    parser.add_argument("--instruction", help="语气指令；默认读取模型清单")
    args = parser.parse_args()

    cues = read_srt(args.srt)
    if args.limit:
        cues = cues[:args.limit]
    if not cues:
        raise SystemExit("SRT 中没有可生成的字幕段")

    model_arg = str(args.model)
    model_id = None
    model_dir = args.model.expanduser()
    if not model_dir.exists():
        model_id, spec = resolve_model(model_arg)
        if spec.get("role") != "tts":
            raise SystemExit("指定模型不是 TTS 模型：{}".format(model_id))
        if not verify_model(model_id):
            print("本机 TTS 模型未就绪，按固定 revision 下载并核验。", flush=True)
            download_model(model_id)
        model_dir = model_path(model_id)
    else:
        try:
            model_id, spec = resolve_model(model_arg)
        except ValueError:
            spec = {}
    speaker = args.speaker or spec.get("default_speaker", "Uncle_Fu")
    language = args.language or spec.get("default_language", "Chinese")
    instruction = args.instruction or spec.get("default_instruction", "")

    args.output.mkdir(parents=True, exist_ok=True)
    print(f"加载本地模型: {model_dir}", flush=True)
    model = load_model(str(model_dir))
    manifest = []
    for index, cue in enumerate(cues, 1):
        print(f"生成 {index:02d}/{len(cues):02d}: {cue['text'][:32]}", flush=True)
        results = list(model.generate_custom_voice(
            text=cue["text"],
            speaker=speaker,
            language=language,
            instruct=instruction,
        ))
        if not results:
            raise RuntimeError(f"第 {index} 段未生成音频")
        sample_rates = {result.sample_rate for result in results}
        if len(sample_rates) != 1:
            raise RuntimeError(f"第 {index} 段的采样率不一致: {sample_rates}")
        audio = np.concatenate([np.asarray(result.audio).reshape(-1) for result in results])
        target = args.output / f"scene-{index:02d}.wav"
        sample_rate = sample_rates.pop()
        pcm16 = np.clip(audio, -1.0, 1.0)
        pcm16 = np.rint(pcm16 * 32767).astype("<i2")
        with wave.open(str(target), "wb") as wav_file:
            wav_file.setnchannels(1)
            wav_file.setsampwidth(2)
            wav_file.setframerate(sample_rate)
            wav_file.writeframes(pcm16.tobytes())
        manifest.append({
            "scene": index,
            "text": cue["text"],
            "audio": target.name,
            "sample_rate": int(results[0].sample_rate),
            "duration_seconds": round(len(audio) / results[0].sample_rate, 3),
            "model": model_id or str(model_dir),
            "speaker": speaker,
            "language": language,
        })
        print(f"完成: {target.name} ({manifest[-1]['duration_seconds']} 秒)", flush=True)

    (args.output / "manifest.json").write_text(json.dumps({
        "model": model_id or str(model_dir),
        "speaker": speaker,
        "language": language,
        "instruction": instruction,
        "clips": manifest,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
