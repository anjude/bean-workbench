# QCK3 大鹅便签日常

## 目标

持续跟进大鹅便签的日常反馈、体验优化、缺陷修复与维护。

## 范围

- 微信小程序：`business-repo/uni-gnotes`。
- 桌面端：`business-repo/utools-gnotes`。
- 小型连续开发在本任务上下文按需走 `dev-flow`，过程记录保留在本任务目录。
- 有独立目标和验收标准的工作另建专项，并建立双向索引。

## 当前状态

新建，待具体维护事项。首页方向从「标题下色块 + 手帐」调整为「标题文字高亮」：用户看了躺平大鹅 Easy 模式截图后，改为文字下半部刷色的马克笔效果，不做手帐。预览已出，待选高亮色与字体。

## 设计预览

- [首页 · 标题文字高亮（当前方向）](plans/首页-文字高亮预览.html)：照躺平大鹅 `.easy-title text` 写法，标题文字挂 `linear-gradient(transparent 72%, 色 0)` 下半部刷色。可切高亮色（暖金/森林绿/跟随面板）、字体（宋体/黑体）、有内容/空状态。附截图原句对照。
- [首页 · 标题色块与轻手帐（已放弃）](plans/首页-手帐色块预览.html)：标题下独立色块 + 格纹纸，用户否掉手帐方向，仅留作记录。

## 关联任务

- `task/daily/QCI1_goose-notes-maintenance/`：原有大鹅便签日常维护记录。
- `task/daily/QBT1_douliu-notes-maintenance/`：更早期的维护记录。
- `task/projects/QBQ1_douliu-notes-miniprogram/`：检查清单执行页专项。
- `task/projects/QCH1_superone-mcp-douliu/`：Superone MCP 扩展专项。
- `task/projects/QCG1_utools-superone-refactor/`：桌面端重构专项。
