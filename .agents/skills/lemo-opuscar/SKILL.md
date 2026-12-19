---
name: lemo-opuscar
description: 使用 Lemo-Opuscar 风格库制作代码绘制的短片、讲解片、动画或宣传片；按用户主题选风格或按用户指定的风格制作。用于新做影片，不用于纯剪辑、裁切或格式转换。
---

# Lemo-Opuscar 视频制作

本 Skill 是对 Lemo-Opuscar 官方 Agent Skill 的 Codex 入口适配。它按用户的主题和影片方向，调用 Lemo-Opuscar 风格库与渲染工具制作视频。上游项目、文档许可和来源版本见 [`SOURCE.md`](SOURCE.md)。

## 制作流程

1. **准备库与环境。** 执行 `sh "<本 Skill 目录>/scripts/setup.sh"`，按输出记录 `$LIB` 路径和缺少的系统工具。Node 20+、FFmpeg 7+、Python 3.11+ 或 `uv` 是基础要求。用户尚未要求开拍时，不预装渲染依赖。
2. **读取上游制作规则。** 用户确定要做影片后，执行 `sh "<本 Skill 目录>/scripts/setup.sh" deps` 安装核心依赖；再读 `$LIB/AGENTS.md`，按影片方向加载 `DIRECTOR.md`、`TECHNIQUE.md` 和相应 `styles/<风格>/STYLE.md`。只有选定风格需要时才安装语音、音乐或专属依赖。所有库更新和依赖安装完成后，再读取 `git -C "$LIB" rev-parse HEAD`，把实际制作所用提交号记入影片工程；之后若再次运行 setup 脚本更新库，重新记录提交号。复现时按该提交号准备独立 checkout，不要把共享库切换到旧版本。
3. **确认内容与风格。** 使用用户已有稿件和明确判断，不擅改事实或观点。用户没指定风格时，先结合主题给出合适风格；仅在影响成片的关键信息无法推断时提问。需要图像生成的风格要先确认本机可调用用户授权的图像工具。
4. **制作和检查。** 按上游流程写 treatment 和分镜，逐帧生成代码画面、旁白/配乐/音效与字幕，渲染后检查关键帧和完整视频。保留可复现工程、成片和素材来源记录；记录 Skill 固定来源与本次运行库提交号，并说明哪些部分来自报道或用户材料，哪些是动画示意。
5. **如实报告工具与成本。** 指明本次用的是 Codex 与 Lemo-Opuscar 库；未实际运行官方构建链时，不称为 Lemo 工作流实测。记录实际耗时、调用的模型与可读取的用量；接口无法提供的账单数据标为未知，不估成实测成本。

## 边界

- Lemo-Opuscar 官方文档主要面向 Claude；在 Codex 中使用是 Agent 适配，成片质量和模型成本需按实际运行评估。
- Lemo 影片由 Agent 写代码绘制或剪辑，不依赖视频生成模型；需要图片生成的指定风格会明确标出并使用用户可用的图像工具。
- 用户提供的素材、第三方音乐/字体/影像、商标和真实人物权益仍按各自来源许可处理。上游影片许可允许作者商业使用自己制作的影片；风格文档有单独许可，查看 [`SOURCE.md`](SOURCE.md) 及上游 LICENSE。
- 用户要求剪辑、裁切或格式转换现有视频时，不调用本 Skill，改用常规媒体工具。

## 上游安装脚本

```bash
sh .agents/skills/lemo-opuscar/scripts/setup.sh
sh .agents/skills/lemo-opuscar/scripts/setup.sh deps
```

如更改工作目录，将 `.agents/skills/lemo-opuscar/scripts/setup.sh` 替换为本 Skill 的绝对路径。第二条命令只在用户已要求制作影片时执行。
