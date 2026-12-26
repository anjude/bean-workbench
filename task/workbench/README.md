# 工作台日常维护

## 目标

这是工作台固定的长期维护上下文，不使用带任务编号的目录。工作台日常维护、零散修补和例行检查都在这里连续记录；有独立目标的专项仍单独建任务。

## 范围

- 工作台根目录文档、`task/`、`kb/`、`.agents/skills/` 和 `script/` 的日常维护。
- 本目录的 `process/` 记录每次维护的经过与结论；`handoff/` 记录需要跨会话接续的状态。

## 边界

- 已有独立目标的专项任务继续使用各自任务目录。
- 没有明确业务需求时，不改动 `business-repo/` 中的业务仓。

## 当前状态

进行中，作为工作台日常维护入口。

## 沉淀候选

- 反复出现的问题先登记到任务或知识库；稳定可复用后再升级为 skill 或脚本。

## dev-flow 单入口重构

将开发流水线收敛为一个入口 skill；需求与设计、后端、前端、验证与交付的细则按需放入 references；跨流程可独立调用的能力保留为 tools。过程记录见 `process/04-dev-flow单入口重构.md`。

## Codex 会话续接钩子

- 自动续接已停用：`~/.codex/hooks.json` 中不再注册 `PostModelRequest`。以下规则保留作手动续接说明；若未来重新启用自动续接，需重新登记 hook 并验证应用信任状态。
- 新会话唯一启动消息只包含来源会话 ID。先读来源会话的实际对话并继续尚未完成的用户目标；只有上下文不足时才查 handoff 补充任务状态，不向用户播报后台读取、置顶或导航过程。经验记录见 `process/07-续接状态核验与如实回报.md`。
- 手动创建续接会话时，新会话需置顶并核验，再注入来源 ID 启动首轮；接手侧仍按续接规则复核置顶并打开，保留脚本生成的会话名。只有后台操作失败、无法核实且与用户目标有关时才简短说明。按已授权记录处理特定自动化迁移。
- 续接标题中的任务目录名保留规范格式，如 `QA92_gknow-daily-续接-02`；脚本会修复旧会话标题中被省略的日期分隔下划线。
- 用户说「切新会话」时，先更新 handoff，再用 `script/codex-hooks/continue-session.py --manual` 触发同一流程；重复触发复用已创建的子会话。
- 脚本不代写 handoff；过程与验证见 `process/03-Codex压缩分支钩子.md`，执行规则见 `.agents/skills/wb-handoff/references/session-continuation.md`。
- 本机配置位于 `~/.codex/hooks.json`，状态/日志位于 `~/.codex/state/session-continuation/`。旧脚本路径保留兼容转调；新增或变更 hook 后按应用 `/hooks` 的实际信任状态启用。
- 已用模拟 app-server 和事件测试验证逻辑；真实 90% 事件、桌面置顶与打开链路仍需实际触发验收。

## 全量 skill 复查与布局优化

- 当时 `.agents/skills/` 的 11 个 skill 入口描述、职责边界、引用路径与长文档布局已复查；过程记录见 `process/05-skill列表复查与布局优化.md`。
- `dev-flow` references 已按任务阶段分目录并建立索引；日常编辑与长期写作规则维护、开发流程与 handoff 的职责已明确。
- 写作风格维护已并入 `bn-tools-edit-flow`，规则保留在其 `references/`，bn 族现有编辑、排版、发布三个入口。
- 验证：`make check` 通过。

## 微信防撤回 skill 内化

将本机原有防撤回安装说明纳入 `.agents/skills/wb-wechat-anti-revoke/`，并同步工作台清单和路由。安装、版本适配与回滚记录见 `process/10-微信防撤回skill内化.md`。

## 工具 skill 命名与图片上传

后续新增独立工具统一使用 `tools-{能力}`，已有族群工具保留原名；通用图片上传见 [tools-image-upload](../../.agents/skills/tools-image-upload/SKILL.md)。变更依据与验证见 [可配置测试专项过程](../projects/QB84_gknow-configurable-assessment/process/02-功能与系统设计.md)。

## Superone MCP skill

`tools-superone` 以「so」为唤起词，能力说明按当前 MCP 工具清单维护，覆盖近期任务、目标、主题记录、物品、清单、组织和 Skill。最近一次校准见 `process/38-SuperoneMCP能力与Skill校准.md`；早期接入记录见 `process/15-Superone-MCP操作skill.md`。

## 回答依据与不确定性

已将「按证据和用户前提回答、区分推论与观测事实、只交代实质性不确定性、关键前提不明时求证」同步到通用回答规范与 beannote 写作规则。过程记录见 `process/18-回答依据与不确定性.md`。

## dev-flow 方案图示要求

所有开发方案都必须提供业务泳道图和系统时序图；简单需求用最少的真实参与方表达，不虚构节点。业务泳道图采用纵向角色列、横向阶段行的连续表格布局，列之间紧邻相接、共享边界且不留间隙；跨列箭头表示交接。规则同步见 `dev-flow/references/00-plan/solution-template.md` 与 `design.md`，过程记录见 `process/16-dev-flow方案双图必需.md`。

## 日常任务编号

新建长期日常任务使用 `task/daily/{任务编号}_{slug}/`，与独立任务共用日期码和当日序号；已有未编号日常目录迁移时保留内容并同步更新所有引用。规则见工作台 `AGENTS.md`、`task/README.md` 和 `task/daily/README.md`，过程记录见 `process/19-日常任务编号.md`。

## 全量任务编号统一

`task/workbench/`、`task/projects/` 和 `task/beannote/topics/` 下的 42 个旧日期编号目录已迁移为统一新版编号，所有现有新版编号保持不变。目录内 README、任务索引、路由文档、工作台记忆和路径引用已同步；续接脚本只按新版任务目录定位和规范标题。过程记录见 `process/20-任务编号统一迁移.md`。

## IMA OpenAPI skill

安装 `tools-ima`，提供 IMA 笔记与知识库操作。下载包来源为 IMA 官方技能 ZIP，包含 `notes`、`knowledge-base` 两个模块，以及 API、图片换链、文件预检和 COS 上传脚本。安装前静态检查发现 API 脚本允许覆盖请求域名，已在工作台副本中移除该覆盖并禁止重定向；凭证只从环境变量或 `~/.config/ima/` 读取，配置文件示例使用目录 `700`、文件 `600` 权限。细节见 `process/21-IMA技能安装与审阅.md`。

## 小程序触屏交互原则

在前端设计规则中补充及时反馈、连续跟手、可中断、按需传递惯性、尊重系统滚动与返回手势、动态效果偏好和真实小程序验收要求。保留平台与项目规范优先，不直接搬用网页 API 或 Apple 视觉样式。细节见 [`development.md`](../../.agents/skills/dev-flow/references/02-frontend/development.md) 和 `process/22-小程序触屏交互原则.md`。

## 微信开放文档 Skill

从 SkillHub 安装 `@tencent-adm/weixin-docs`，在工作台规范化为 `tools-weixin-docs`提供微信生态官方文档只读检索，并在 `wb-router` 中添加路由。Skill 附带 `wxdoc.mjs` 作为 MCP 不可用时的只读命令行入口；不需要 API Key。安装与审阅见 `process/23-微信开放文档Skill安装.md`。

## 小红书单篇图文与评论采集

新增 `tools/xhs-research/xhs_study.py`，从单篇分享链接调用 MediaCrawler，默认最多采集 200 条一级评论、可访问的二级回复和笔记配图；按次隔离结果，并过滤昵称、用户 ID 与分享令牌。遇到登录验证、验证码或访问限制即停。规则与静态审阅见 `process/24-小红书单篇采集脚本.md`。

## 默认通俗表达

Codex 默认用通俗中文先说结论和动作，必要时顺手解释专业词；用户追问或要求深入时再展开背景与原理。规则写入工作台 `AGENTS.md`，过程见 `process/25-默认通俗表达.md`。

## 视频制作 Skill 收敛

工作台当前由 `lemo-opuscar` 负责一般影片制作，`tools-srt-whiteboard-animation` 保留 SRT 白板动画专用流程；仅旧产品视频 Skill 从活跃目录与路由中撤下。设计方案见 [Lemo 视频 Skill 统一方案](plans/2026-11-29-lemo-video-skill.md)，执行与验收见 [Lemo 视频制作 Skill 收敛记录](process/27-视频制作Skill收敛至Lemo.md)。归档样片仍依赖的产品视频上游源码保留作历史复现。

## 个人待办与每日计划

HR 插件是工作台唯一的快捷命令入口，提供 `$hr:help`、`$hr:command`、`$hr:todo`、`$hr:capture`、`$hr:task`、`$hr:so`。源码见 [`tools/hr-plugin/README.md`](../../tools/hr-plugin/README.md)。Superone 命令使用当前 Codex 已连接的 MCP；每日计划继续由 `tools-personal-todos` 从本机 SQLite 和 BN 热任务生成，每天上海时间 09:55 供阅读。每日计划实现与验收见 [个人待办记录](process/29-个人待办与每日计划.md)。

## 新写正式评审文档使用 HTML

需求分析、PRD 审查、技术方案、架构/业务分析、测试设计和复盘等正式人读文档，新写时默认使用原生单文件 HTML；README、handoff、process、AGENTS、Skill 和规则文档继续用 Markdown，已有 Markdown 不迁移。由 [`tools-html-document`](../../.agents/skills/tools-html-document/SKILL.md) 统一提供模板与离线检查；本次取舍和验收见 [过程记录](process/30-正式评审文档HTML规则.md)。

新技术方案默认使用居中正文加左侧固定目录的 HTML，理解和评审材料按需紧跟相关正文；窄屏目录在正文前，打印时隐藏目录。已交付文档不迁移。其他新评审文档仍使用通用 HTML 模板。技术方案模板见 Skill 文档，检查命令见 Skill 的离线检查章节。

## 专项任务目录收敛

各类专项统一放入 `task/projects/`，归档放入其 `archive/`；任务定位、引用及验证见 [过程记录](process/36-专项任务目录收敛.md)。
