# 本地音乐生成：YuE2

YuE2 Studio 使用 Apple Silicon 的 MLX 运行 YuE2。模型权重由来源采集器的 `hr models` 管理，生成器和解码器需同时安装：

```sh
hr models download yue2-3b-mlx
hr models download yue2-vae
hr models list
```

模型默认放在 `.agents/local-config/models/music/`，目录按模型 ID 和固定 revision 隔离，下载后校验权重大小及 SHA-256。`HR_MUSIC_MODEL_CACHE_DIR` 可更改模型缓存根目录，工作台生成入口会按该配置准备模型链接。运行代码和独立 Python 环境放在 `.agents/local-config/yue2-studio/`，Studio 的生成文件放在其中的 `data/songs/`。

## 安装与启动

需要 Apple Silicon Mac、macOS 14.2 以上、Python 3.12、`uv` 和 `ffmpeg`。运行环境使用 [YuE2 Studio](https://github.com/ianiv/YuE2) 固定提交 `a17f2633450d1c8f8eba5a0ff9ae10b4fe57d9f7`，其 MLX 依赖由项目锁文件固定。首次安装示例：

```sh
git clone https://github.com/ianiv/YuE2.git .agents/local-config/yue2-studio
git -C .agents/local-config/yue2-studio checkout a17f2633450d1c8f8eba5a0ff9ae10b4fe57d9f7
cd .agents/local-config/yue2-studio
uv sync --no-dev
cd ../../..
python3 tools/yue2/music.py check
cd .agents/local-config/yue2-studio
uv run python scripts/setup.py
uv run yue2-studio
```

浏览器打开 `http://127.0.0.1:8765`。在 Create 中描述音乐风格，歌词栏使用没有歌词的段落标签，例如 `[Intro: piano]`、`[Instrumental]`、`[Outro]`，即可尝试纯音乐。生成时间与长度、配置和机器负载有关。该工具在本机生成；乐谱渲染和预览音色可能联网。模型许可及作品使用条款见 [YuE2 模型许可](https://github.com/multimodal-art-projection/YuE/blob/main/MODEL_LICENSE)。

## 工作台命令行生成

工作台 skill 入口为 `.agents/skills/tools-music-generation/SKILL.md`。准备 UTF-8 JSON，填写 `style` 和 `lyrics`：

```json
{
  "style": "cinematic ambient, dark suspense, instrumental, no vocals",
  "lyrics": "[Intro]\n[Instrumental]\n[Outro]",
  "cot": "off",
  "seed": 1234,
  "semantic_sampling": {"max_tokens": 800}
}
```

执行：

```sh
python3 tools/yue2/music.py check
python3 tools/yue2/music.py generate --request /绝对路径/请求.json --out /绝对路径/新输出目录
```

工具通过干净的运行目录隔离下载缓存，保留原始模型文件；首次运行在同一磁盘卷上建立硬链接，不重复占用权重空间。生成完成后在输出目录提供 `audio.mp3`、`song/audio.flac` 和结果记录。默认快速预设和低内存模式；可使用 `--preset quality`、`--memory-budget-gib` 调整。`semantic_sampling.max_tokens` 限制生成长度，结果中的 `truncated.semantic` 为 `true` 时音频可能在结尾截断。
