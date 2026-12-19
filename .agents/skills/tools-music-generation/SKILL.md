---
name: tools-music-generation
description: 使用工作台本机 YuE2 生成歌曲、说唱或纯音乐，按用户要求编写歌词和音乐风格，输出可试听音频。适用于需要本机生成音乐或为视频制作配乐；不负责语音朗读或视频制作。
---

# 本机音乐生成

使用 Apple Silicon 上的 YuE2 Studio 生成歌曲或配乐。安装、模型管理与运行要求见工作台 `tools/yue2/README.md`。先按用户要求决定纯音乐或带歌词；用户未指定时结合用途处理，歌词与风格可随创作任务调整。

1. 准备 UTF-8 JSON 请求，包含 `style`（音乐风格描述）、`lyrics`（歌词，纯音乐可用 `[Intro]\n[Instrumental]\n[Outro]`）、`cot`（`off`、`melody` 或 `full`）和可选 `seed`、`semantic_sampling.max_tokens`。段落标签用 `[Verse]`、`[Chorus]` 等；`cot: off` 可直接生成。用户给定歌词时保留原文。
2. 执行 `python3 tools/yue2/music.py generate --request 请求.json --out 新输出目录`。默认快速预设、低内存模式；输出目录应位于当前任务或用户指定位置，且不能覆盖已有目录。生成器会检查本机模型并生成 FLAC 和 `audio.mp3`。首次安装及权重下载按 README 操作。
3. 根据运行输出与 `song/result.json` 确认完成和长度；如 `truncated.semantic` 为 true，说明生成达到 token 上限，可能截断结尾，告诉用户并可按需求调整重做。试听文件用绝对路径展示，同时保留用户需要的歌词。

`python3 tools/yue2/music.py check` 准备运行目录；完整权重校验在实际生成时执行。内存压力过高时等待资源恢复或请用户关闭占用较高的应用，不自行结束用户进程。作品使用许可见 `tools/yue2/README.md`。
