# 本机旁白、字幕和音画合成

用户要求给白板动画配音、同步字幕或生成对应的最终 MP4 时，使用本流程。所有推理在本机完成，生成内容不上传到云端。保留原始 SRT 文本，不擅自改写旁白。

## 模型和默认设置

- TTS：`qwen3-tts-12hz-1.7b-customvoice-8bit`，模型和语音 token 权重由 `tools/source-collector/src/workbench_source_collector/model-catalog.json` 固定 revision、文件大小与 SHA-256。
- 强制对齐：`qwen3-forced-aligner-0.6b-8bit`，逐词或逐汉字生成时间戳；模型上限为单段音频 5 分钟。
- 默认音色 `Uncle_Fu`，语言 `Chinese`；普通话旁白保持平稳、克制、清晰，语速自然，重点适度停顿，不夸张煽情。
- 默认字幕字号 28 px（1080×600 画布），窄幅半透明深色圆角卡片，暖金色细边饰；长句按文字宽度平衡换行。
- 模型权重只放在 `.agents/local-config/models/{tts,asr}/`；该目录被 Git 忽略。模型 ID、revision 与校验摘要放在来源采集器注册表中。

## 环境

- Apple Silicon macOS、Python 3.10+、FFmpeg/ffprobe。
- TTS 生成与强制对齐使用 `tools/source-collector/.venv-asr/bin/python`。该环境需通过 `pip install -e '.[asr-macos]'` 安装 MLX-Audio 与 Hugging Face Hub。
- 中文字幕卡片渲染使用本 Skill 的 `.venv/bin/python`，依赖由 `scripts/prepare_env.py` 安装，其中包含 Pillow。
- 先在工作台根目录运行 `hr models list`。模型未安装或校验失败时运行 `hr models download qwen3-tts-12hz-1.7b-customvoice-8bit` 和 `hr models download qwen3-forced-aligner-0.6b-8bit`；下载器固定 revision 并核对全部登记权重。

## 生成步骤

以下变量均使用绝对路径：

- `<SKILL_DIR>`：`.agents/skills/tools-srt-whiteboard-animation`
- `<WHITEBOARD_DIR>`：含逐幕 `scene-01-*-whiteboard.mp4` 等文件及原始 SRT 的目录
- `<SRT>`：旁白原文 SRT；每条 SRT 必须与对应一幕配音文本一致
- `<AUDIO_DIR>`：旁白 WAV、`manifest.json`、总轨和时间轴的工作目录
- `<FINAL_MP4>`：最终成片路径

1. 按 SRT 条目逐幕生成 WAV。默认模型从本机模型注册表解析；缺失时自动从已固定 revision 下载并校验。

   ```bash
   tools/source-collector/.venv-asr/bin/python <SKILL_DIR>/scripts/generate_narration.py \
     --srt <SRT> --output <AUDIO_DIR>
   ```

   可先用 `--limit 1` 生成第一段试听；用户已确认音色和语气时，直接生成全部。可用 `--model`、`--speaker`、`--language`、`--instruction` 覆盖本次设置。`manifest.json` 记录文本、模型、音色、语言、采样率和时长。

2. 拼接各幕音频，按语音时长给视频分配时长，并用本机 ForcedAligner 生成同步字幕。各幕动画默认压缩到至少 20.2 秒；长旁白按实际时长再留 0.8 秒收尾，减少静默空档。原始逐幕视频和 SRT 不覆盖。

   ```bash
   tools/source-collector/.venv-asr/bin/python <SKILL_DIR>/scripts/prepare_narration_timeline.py \
     --source-srt <SRT> --whiteboard-dir <WHITEBOARD_DIR> --audio-dir <AUDIO_DIR>
   ```

   输出 `旁白字幕-同步.srt`、`<AUDIO_DIR>/配音总轨.wav` 与 `<AUDIO_DIR>/timeline.json`。时间戳无法精确对齐时会显式标记 `coarse_chunk`，并按字数和标点均分；交付时说明降级情况。

3. 将同步字幕烧录到画面，并同时将可切换字幕轨与旁白音轨封装进 MP4。

   ```bash
   <SKILL_DIR>/.venv/bin/python <SKILL_DIR>/scripts/render_narrated_final.py \
     --whiteboard-dir <WHITEBOARD_DIR> --audio-dir <AUDIO_DIR> --output <FINAL_MP4>
   ```

   `--font-size` 可调整字幕字号，`--font-file` 可指定中文字体，`--srt` 可指定同步字幕路径，`--work-dir` 可把中间渲染文件放到单独目录。中间逐幕片段写入 `<AUDIO_DIR>/render/`。

## 交付检查

- 确认最终 MP4 同时有 H.264 视频、AAC 音频和 `mov_text` 字幕轨；字幕已烧录在画面里，也能由播放器开关。
- 对比视频、旁白总轨和字幕的末尾时间；抽看开场、中段和收尾字幕，确认字体、换行、遮挡和音画衔接。
- 使用精确对齐时记录 `word_aligned`；使用均分降级时告知用户字幕时间精度有限。
- 保留本机模型缓存、同步 SRT、配音总轨和可复用脚本；不提交模型权重或本机虚拟环境。
