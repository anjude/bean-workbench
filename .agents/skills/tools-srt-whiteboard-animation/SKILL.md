---
name: tools-srt-whiteboard-animation
description: 将 SRT 字幕做成暖米黄纸张底的流式笔迹白板动画 MP4；按需加入本机 TTS 旁白、同步字幕并合成音画。当用户要求字幕转白板动画、手绘讲解视频或按字幕分镜逐笔绘制时使用。
---

# SRT 白板动画（mask 编排 + stream 画法）

把 SRT 字幕转成白板手绘动画：**编排**沿用分区遮罩揭示（按叙事顺序逐区域揭示、未开始区域完全隐藏、重叠用 `protectedRegions` 保护）；**画法**使用流式笔迹——每个区域在自己的允许掩码内，笔尖沿骨架/网格连续滑行落墨（起笔 ink → 添彩 color），所有区域共享一张持久画布，已画完的区域保留在画布上。所有面向用户的说明、分镜、配置和界面文字必须使用中文。

与逐格跳变或矩形擦除不同：本 skill 的笔迹是**连贯流动**的；与整图 stream 不同：本 skill 按**字幕叙事分区**依次作画，可控制每个元素的出场顺序与时序。

## 默认实现参数

| 项目 | 默认要求 |
|---|---|
| 纸张背景 | 生成图使用暖米黄旧纸色（建议 `#F5EBD7`）；渲染时从原图距四角内缩取样染底，禁止纯白。 |
| 画法 | 每区域 stream 连续笔迹：起笔 `ink`（铺线稿）→ 添彩 `color`（还原原色）；权重 `ink:color = 2:1`。 |
| 笔迹路径 | `--ink-path grid`（网格，默认，稳）或 `skeleton`（骨架追踪，线稿清晰的插画更贴合）。 |
| 上色风格 | `--color-fill contour-wipe`（轮廓扫描，默认）或 `brush`（沿轨迹刷）。 |
| 未绘制区域 | 区域的允许掩码 = 矩形 `region` 扣除「后续区域 + protectedRegions」；未开始区域完全隐藏。 |
| 时长来源 | 每张图的 `sceneDurationMs` 来自该幕字幕的时间跨度（建议 25–35 秒/幕）。 |
| 编辑框 | 预览台默认显示全部编号编辑框；编辑框不属于动画画面内容。 |
| 字幕与声音 | 白板绘制阶段输出静音画面；用户要求配音或字幕时，可调用 `references/narration-subtitles.md` 走本机 TTS、强制对齐、字幕样式和音画合成。 |

## 统一出图视觉规范（强制）

所有场景的源图必须遵循同一套视觉语言；生成前把以下要求完整写入出图提示词，生成后逐条检查：

- **风格与构图：** 极简手绘插图、纯素描草图风格、克制简洁的涂鸦美学。以概念表达为主，不追求写实；构图简洁、背景干净、大量留白，整体情感平和、清晰，系列内线条/人物/配色一致。
- **颜色与材质：** 米色纸张背景 `#F5EBD7`、深灰色草图线条；仅可用红色、橙色、蓝色 作少量概念性点缀。不得使用其他强调色、高饱和度配色或复杂纹理。
- **人物与对象：** 对象以简洁轮廓、少量线条和留白表达，强调关系/变化/核心概念，而非真实比例、材质与细节。
- **绝对禁止：** 场景源图中的任何文字、词语、字母、数字、字体或标签；写实感、摄影细节、3D 效果、绘画质感；复杂场景、密集背景、繁复装饰和高饱和度画面。
- **绘制手部：** 本 Skill 自带的 `assets/drawing-hand.png` 已移除笔杆文字。若换用含品牌或个人标识的手部素材，只有用户明确要求保留时才可使用该版本；否则先去掉标识或使用无字素材。

## 执行方式与确认

- 用户明确要求“生成最终版 MP4”或同等意思时，直接完成分镜、素材检查、标注、预览、逐幕渲染和合并，不在阶段之间停下来等确认。任务已确定使用旁白与字幕时，同时按 `references/narration-subtitles.md` 完成音画版；已选定的本机模型、音色和字幕样式直接沿用。复用已经存在且通过检查的线稿与标注；不需要时不重复生成。
- 只有遇到实质卡点才暂停并说明，例如缺少必需素材、字幕与画面无法对应、标注存在越界/错序/明显漏区、关键创作选择无法合理推断、渲染失败，或工具要求用户进行无法代办的本地操作。能够依据现有资料合理处理的小问题先自行修正并记录。
- 用户只要求方案、分镜或阶段性素材时，交付该阶段供用户审阅；只有后续工作确实依赖用户选择且无法合理推断时才等待确认。
- 用户明确要求中间审阅或指定某一步停下时，按其要求暂停。用户的具体要求优先于默认连续执行规则。
- 预览台用于需要编辑或人工核对标注的场景；现有标注通过结构和编号预览检查时，可直接渲染，不强制打开预览台。若确需预览台而浏览器策略阻止访问 `file://` 页面，不要尝试绕过；说明限制并请用户手动打开本地预览台。

## 工作流程

1. **读字幕、出策略（不生成图片）。** 用 `scripts/parse_srt.py` 把 SRT 解析成字幕条并按 25–35 秒/幕给出建议分镜。据此确定每幕的场景编号、核心表达、画面主体、字幕区间与 `sceneDurationMs`。每幕只表达一个核心意思。用户要求最终 MP4 时，检查策略覆盖主线后继续；有实质歧义再询问。
2. **准备线稿。** 优先复用已有正式线稿。缺图时按“统一出图视觉规范”逐幕生成 16:9 暖米黄旧纸张底线稿图，背景 `#F5EBD7`，主体间保留充足留白；不得生成文字、复杂照片、重叠对象或与规范冲突的元素。用户要求阶段审阅时展示线稿并等待反馈。
3. **先读字幕再看图，然后标注。** 先阅读该图对应字幕、实际查看图片并获取原图像素宽高；不得只凭字幕臆测画面，也不得只按位置排序。按“场景铺垫 → 关键人物/物体 → 动作冲突或变化 → 反应/结果”的语义顺序安排绘制。复用已有标注或创建 `<图片名>.annotation.json`；需编辑或人工核对时打开预览台并载入该目录。
4. **生成并检查区域预览图。** 用 `render_annotation_preview.py` 输出编号/方向检查图，核对分区与叙事顺序一致、区域都在画布内、重叠主体用 `protectedRegions` 保护。发现问题先修正；用户要求阶段审阅时再停下等反馈。
5. **按需调整标注。** 需要修改时，在预览台调整区域、名称、方向、开始/结束时间与字幕，或拖动模块列表调整顺序；保存回原 `.annotation.json`。若检查图准确表达区域和顺序，直接使用现有 JSON，不为保存而改动配置。只有无法合理判断的关键歧义才暂停询问。
6. **命令行渲染成片。** 用 `render_stream_whiteboard.py` 逐幕生成全清 MP4，抽查开场、任意重叠模块中段和结尾；发现问题先修复并重渲染。
7. **多幕合并（仅适用于多幕）。** 用 `merge_scenes.py` 按顺序合并单幕成片，检查合并顺序与总时长后交付最终视频。用户只要求单幕时交付该单幕。
8. **旁白字幕（按用户要求）。** 读取 [`references/narration-subtitles.md`](references/narration-subtitles.md)，用本机 TTS 生成旁白、ForcedAligner 对齐字幕，并将字幕压制及音频合入最终 MP4。已有用户选择时直接复用，不重复询问。

## 目录约定

在用户项目中创建：

```text
assets/whiteboard/<项目名>/
  scene-01-<名称>.png
  scene-01-<名称>.annotation.json     # 与 png 同名
  scene-01-<名称>-whiteboard.mp4      # 成片
  scene-01-<名称>-preview.mp4         # 真实片段（预览台生成，低清）
```

图片与配置必须同名：`foo.png` 对应 `foo.annotation.json`。预览台据此自动加载配置。

## 语义排序与像素级标注（必须执行）

1. **阅读依据：** 标注前必须同时具备字幕与已查看的原图。缺任一项先索取，不得生成标注。
2. **顺序依据：** `sequence`、`startMs` 与 `label` 必须反映字幕中的事件先后，而非仅按从左到右、从上到下或视觉显眼程度。
3. **坐标依据：** 每个模块输出原图坐标系的整数像素 `x`、`y`、`width`、`height`；原点左上角，禁止百分比/比例/估算坐标或省略尺寸。`canvas.width`/`canvas.height` 必须等于原图像素尺寸。
4. **模块字段：** 每个元素含 `sequence`、`narrativeRole`、`subtitle`、`region`、`reveal`、`handPath`。`narrativeRole` 用中文说明其在字幕中的叙事作用；`subtitle` 存该区域对应的字幕文本（来自 SRT，供预览台联动与后续用途）；`sequence` 从 1 起连续。
5. **校验：** 生成预览前检查每个区域是否在画布内、是否覆盖对应可见主体、是否与字幕事件相符；重叠主体用 `protectedRegions` 保护后绘制模块。

## 时序模型（stream 画法专用）

- **每幕总时长** `sceneDurationMs` 来自该幕字幕时间跨度（`parse_srt.py` 的 `scenes[].sceneDurationMs`）。
- **区域串行作画：** stream 画法是一支笔在动，同一幕内各区域应**在时间上依次进行**（`startMs` 不重叠）：下一区域从上一区域 `startMs + durationMs`（+ 可选 100–300ms 呼吸）开始。若 `startMs` 重叠，渲染器仍按顺序处理，但视觉上不再是并发。
- **区域内 ink→color：** 每个区域的 `durationMs` 会按 `ink:color = 2:1` 切成起笔段和添彩段。`durationMs` 由预览台的**开始/结束时间**决定（结束−开始），可对齐该区域对应字幕的时长；也可用 150 像素/秒 × 绘制距离作为初始估算。
- **凝视收尾：** 全部区域画完后自动补到 `sceneDurationMs`，并保证结尾至少停留 0.5 秒完整原图。
- `reveal.direction` 在 stream 画法下**不决定真实笔迹**（笔迹由骨架/网格自动生成），仅供预览台的矩形代理演示；保留它是为了预览台可用。

## 遮罩不变量（编排层，必须执行）

- 在时间 `t`，模块仅可显示其 `reveal.startMs ≤ t` 之后、且不超过当前作画进度的像素；未开始模块的任何线条/填充/图像都不得出现。
- 每个区域的**允许掩码** = 矩形 `region` 扣除全部**后续模块的 `region`**，再扣除本模块 `reveal.protectedRegions`。stream 落墨被限制在允许掩码内，因此后续区域不会提前露线。
- `protectedRegions` 采用与 `region` 相同的原图整数像素坐标，用于矩形过大、主体交叠或背景线条可能泄露的情况。
- 渲染器已实现"限制在允许掩码内落墨 → 后续区域与保护区天然不被触碰"的顺序；预览台矩形代理用等价的 `destination-out` 扣除演示同一编排。

## 配置示例

```json
{
  "sceneId": "scene-01",
  "canvas": { "width": 1672, "height": 941 },
  "storyBasis": "该幕字幕的事件摘要",
  "sceneDurationMs": 9000,
  "elements": [
    {
      "id": "rockery",
      "label": "假山场景",
      "sequence": 1,
      "narrativeRole": "故事的场景铺垫",
      "subtitle": "猴子山上，一只小猴子坐在假山顶端，手里拿着香蕉。",
      "type": "structure",
      "region": { "x": 20, "y": 120, "width": 540, "height": 780 },
      "reveal": { "direction": "top_to_bottom", "startMs": 300, "durationMs": 2600, "maskPaddingPx": 22, "protectedRegions": [] },
      "handPath": { "start": [290, 130], "end": [290, 890], "easing": "easeInOut" }
    }
  ]
}
```

> `direction` / `handPath` 仅供预览台矩形代理使用；成片笔迹由 stream 自动生成，无需精调。

## 使用脚本

白板绘制脚本用 skill 内 `.venv` 的解释器运行；旁白生成与时间轴对齐用 `tools/source-collector/.venv-asr`，字幕图层渲染用 skill 内 `.venv`。旁白完整命令见 `references/narration-subtitles.md`。令 `<SKILL_DIR>` 指向本 Skill 目录，避免依赖当前工作目录；所有输入与输出都传完整路径。

1. **准备环境**（首次或缺依赖时）：
   ```bash
   python3 <SKILL_DIR>/scripts/prepare_env.py --check   # 探测；成功末行输出 ENV_PY=<路径>
   python3 <SKILL_DIR>/scripts/prepare_env.py           # 缺则建立隔离环境并安装 opencv-python/numpy/av/Pillow
   ```
2. **解析字幕 + 建议分镜**：
   ```bash
   python3 <SKILL_DIR>/scripts/parse_srt.py <字幕.srt> --target-sec 30 --min-sec 25 --max-sec 35
   ```
3. **区域编号预览图**：
   ```bash
   <ENV_PY> <SKILL_DIR>/scripts/render_annotation_preview.py <图片> <标注> <预览图输出>
   ```
4. **预览台（无需服务器）**：在 Chrome / Edge 打开 `<SKILL_DIR>/assets/preview.html`，点"打开文件夹"选目录 → 载入全部图片+同名标注 → 拖拽编辑 → "保存"写回原文件。写回需 File System Access API；其它浏览器改为下载后手动覆盖。渲染仍走命令行（下面第 5 步）。
5. **渲染单幕成片**：
   ```bash
   <ENV_PY> <SKILL_DIR>/scripts/render_stream_whiteboard.py <图片> <标注> <输出mp4> <SKILL_DIR>/assets/drawing-hand.png \
       [--ink-path grid|skeleton] [--color-fill contour-wipe|brush] [--total-ms <毫秒>]
   ```
   `--total-ms` 缺省时用标注里的 `sceneDurationMs`。末行输出 `OUTPUT=<路径>`。
6. **多幕合并**：
   ```bash
   <ENV_PY> <SKILL_DIR>/scripts/merge_scenes.py --inputs 幕1.mp4 幕2.mp4 幕3.mp4 --output final.mp4
   ```

## 质量检查

渲染前/后确认：

- 首帧为干净的暖米黄旧纸张底，没有提前露出线条。
- 已阅读对应字幕并实际查看原图；`canvas` 与原图像素尺寸一致，所有 `region` 为整数像素坐标且在画布内。
- `sequence`、`startMs` 与字幕事件顺序一致；预览图编号/标签/区域来自同一份标注 JSON。
- 在开场、任意重叠模块中段、所有模块完成后三个时间点检查：未绘制模块均不可见，重叠保护区不漏出，最终帧显示完整原图。
- 笔尖贴近正在推进的笔迹；线稿清晰的插画可用 `--ink-path skeleton` 让笔迹更贴合。
- 所有模块结束后停留至少 0.5 秒完整原图。
- 多幕合并后顺序、时长与字幕分镜一致。

如需修改画面绘制效果，先在预览台（`<SKILL_DIR>/assets/preview.html`）调整标注（区域/顺序/时序）并保存，再命令行渲染。白板绘制阶段的逐幕 MP4 不含字幕和音轨；如果另行执行旁白字幕流程，最终 MP4 可压制字幕并混入音轨。

## 来源与许可

本 Skill 来源于 [geeklee/srt-whiteboard-animation](https://github.com/geeklee/srt-whiteboard-animation)，接入版本与工作台适配记录见同目录 `SOURCE.md`。上游 MIT 许可全文保留在 `LICENSE`。
