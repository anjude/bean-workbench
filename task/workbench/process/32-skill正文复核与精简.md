# Skill 正文复核与精简续记

## 范围和体量

- 范围：43 个工作台顶层及嵌套 SKILL.md；排除插件缓存及业务仓。
- 与上一轮记录时的入口总量相比：393,559 → 355,505 字节，变化 -38,054 字节；43 个入口均保留。
- `tools-natural-writing/SKILL.md`：37,033 → 3,316 字节；三个原参考文件保留，增加入口优先级说明。
- 星耀六个专项入口：56,867 → 53,420 字节；新增共享环境文档 2,344 字节，合计减少 1,103 字节。
- `utools-plugin-selfcheck`：16,370 → 16,118 字节，保留只读、自查与安全判定。

## 正文逐项初筛

下表扫描每份正文标题及包含相关词的行，帮助定位需要人判断的内容；数字是关键词命中行数，不是逐条分类或删改结论。未修改项不代表已完成逐句实质审查。

| 文件 | 正文主要章节 | 边界线索行 | 检查线索行 | 判断线索行 | 本轮处理 |
| --- | --- | ---: | ---: | ---: | --- |
| [bn-tools-edit-flow](../../../.agents/skills/bn-tools-edit-flow/SKILL.md) | AI 辅助编辑、按请求推进、事实与计算、写作规则应用与维护 | 1 | 6 | 10 | 保留，待按实际任务进一步核验 |
| [bn-tools-format-flow](../../../.agents/skills/bn-tools-format-flow/SKILL.md) | beannote 排版、公众号排版、小红书逐页图文、图片 | 1 | 7 | 5 | 保留，待按实际任务进一步核验 |
| [bn-tools-publish-flow](../../../.agents/skills/bn-tools-publish-flow/SKILL.md) | 公众号发布、凭证、上传与草稿、公开发布与状态 | 8 | 4 | 1 | 保留，待按实际任务进一步核验 |
| [dev-flow](../../../.agents/skills/dev-flow/SKILL.md) | 开发流程、动手前与交付前、流程、入口路由 | 12 | 18 | 7 | 保留，待按实际任务进一步核验 |
| [dev-flow-tools-db-query](../../../.agents/skills/dev-flow-tools-db-query/SKILL.md) | backend-superone 数据库只读排查、边界、环境语义、连接方式 | 8 | 4 | 2 | 保留，待按实际任务进一步核验 |
| [dev-flow-tools-repo](../../../.agents/skills/dev-flow-tools-repo/SKILL.md) | 仓库上下文与分支部署、仓与路径、后端仓、前端仓 | 8 | 8 | 6 | 保留，待按实际任务进一步核验 |
| [dev-flow-tools-svg-assets](../../../.agents/skills/dev-flow-tools-svg-assets/SKILL.md) | SVG 与品牌图标资产、适用范围、一、通用策略、二、carbon 品牌特化 | 0 | 4 | 3 | 保留，待按实际任务进一步核验 |
| [finance-tools-investment](../../../.agents/skills/finance-tools-investment/SKILL.md) | 理财分析、每日持仓与成交补登、A 股账户数据、挂单与成交 | 9 | 4 | 5 | 保留，待按实际任务进一步核验 |
| [lemo-opuscar](../../../.agents/skills/lemo-opuscar/SKILL.md) | Lemo-Opuscar 视频制作、制作流程、边界、上游安装脚本 | 1 | 1 | 2 | 保留，待按实际任务进一步核验 |
| [superone-mcp-install](../../../.agents/skills/superone-mcp-install/SKILL.md) | Superone MCP 接入、登录与凭证、配置 Codex、验证与失败处理 | 7 | 8 | 0 | 保留，待按实际任务进一步核验 |
| [tools-article-illustration](../../../.agents/skills/tools-article-illustration/SKILL.md) | 中文文章图解、先确定交付范围、从内容到图、按任务继续 | 4 | 3 | 4 | 保留，待按实际任务进一步核验 |
| [tools-backend-auth](../../../.agents/skills/tools-backend-auth/SKILL.md) | backend-superone 环境鉴权、授权与边界、调用 | 9 | 3 | 0 | 保留，待按实际任务进一步核验 |
| [tools-content-maintenance](../../../.agents/skills/tools-content-maintenance/SKILL.md) | 鹅懂个啥内容维护、内容与本地备份、按用户要求维护、每日一问题库 | 8 | 14 | 8 | 保留，待按实际任务进一步核验 |
| [tools-editable-diagrams](../../../.agents/skills/tools-editable-diagrams/SKILL.md) | 可编辑的技术图表、先看用户要做什么、把关系画对、交付前 | 0 | 4 | 2 | 保留，待按实际任务进一步核验 |
| [tools-html-document](../../../.agents/skills/tools-html-document/SKILL.md) | HTML 文档、本地定时刷新、技术方案侧栏手册 | 2 | 2 | 3 | 保留，待按实际任务进一步核验 |
| [tools-ima](../../../.agents/skills/tools-ima/SKILL.md) | tools-ima、⛔ 全局规则 — 执行任何操作前阅读、模块决策表、Credential Check | 12 | 7 | 1 | 保留，待按实际任务进一步核验 |
| [tools-image-upload](../../../.agents/skills/tools-image-upload/SKILL.md) | 图片上传、使用、自媒体工作台接入、账号与环境 | 4 | 3 | 0 | 保留，待按实际任务进一步核验 |
| [tools-music-generation](../../../.agents/skills/tools-music-generation/SKILL.md) | 本机音乐生成 | 0 | 2 | 2 | 保留，待按实际任务进一步核验 |
| [tools-natural-writing](../../../.agents/skills/tools-natural-writing/SKILL.md) | 自然写作与去 AI 味、按语境判断、执行与交付 | 0 | 1 | 10 | 压缩重复流程；保留语境判断 |
| [tools-personal-todos](../../../.agents/skills/tools-personal-todos/SKILL.md) | 个人待办与每日计划、执行、每日计划、完成后置顶会话 | 0 | 0 | 1 | 保留，待按实际任务进一步核验 |
| [tools-srt-whiteboard-animation](../../../.agents/skills/tools-srt-whiteboard-animation/SKILL.md) | SRT 白板动画（mask 编排 + stream 画法）、默认实现参数、统一出图视觉规范（强制）、执行方式与确认 | 7 | 10 | 6 | 保留，待按实际任务进一步核验 |
| [tools-superone](../../../.agents/skills/tools-superone/SKILL.md) | Superone MCP、近期任务、清单、Skill 管理 | 4 | 1 | 2 | 保留，待按实际任务进一步核验 |
| [tools-wechat-article-reader](../../../.agents/skills/tools-wechat-article-reader/SKILL.md) | 公众号文章读取器、执行、使用结果、查看正文图片 | 2 | 1 | 2 | 保留，待按实际任务进一步核验 |
| [tools-weixin-docs](../../../.agents/skills/tools-weixin-docs/SKILL.md) | 微信开放文档、何时使用、何时不要使用、安装 | 10 | 0 | 6 | 保留，待按实际任务进一步核验 |
| [tools-whiteboard-illustration](../../../.agents/skills/tools-whiteboard-illustration/SKILL.md) | 白板风格插图、视觉规范、制作与交付 | 2 | 2 | 0 | 保留，待按实际任务进一步核验 |
| [tools-xingyao-announcement-analysis](../../../.agents/skills/tools-xingyao-announcement-analysis/SKILL.md) | 公告搜索 Skill、环境与凭证、用法、在技能根目录下执行： | 2 | 0 | 0 | 公共环境抽取；保留专项功能 |
| [tools-xingyao-api](../../../.agents/skills/tools-xingyao-api/SKILL.md) | 概述、快速上手、参数格式说明、数据接口调用模式 | 4 | 4 | 0 | 保留，待按实际任务进一步核验 |
| [tools-xingyao-etf-dca](../../../.agents/skills/tools-xingyao-etf-dca/SKILL.md) | ETF定投计算器 Skill、核心特性、环境与凭证、使用方法 | 2 | 0 | 0 | 公共环境抽取；保留专项功能 |
| [tools-xingyao-factor-analysis](../../../.agents/skills/tools-xingyao-factor-analysis/SKILL.md) | 因子分析 Skill、环境与凭证、使用流程、IC 分析 | 2 | 0 | 1 | 公共环境抽取；保留专项功能 |
| [tools-xingyao-fundamental-analysis](../../../.agents/skills/tools-xingyao-fundamental-analysis/SKILL.md) | A股基本面指标、概述、环境与凭证、使用方法 | 12 | 3 | 0 | 公共环境抽取；保留专项功能 |
| [tools-xingyao-technical-analysis](../../../.agents/skills/tools-xingyao-technical-analysis/SKILL.md) | A股技术指标计算、概述、重要声明、环境与凭证 | 2 | 0 | 4 | 公共环境抽取；保留专项功能 |
| [tools-xingyao-watchlist](../../../.agents/skills/tools-xingyao-watchlist/SKILL.md) | 自选股管理 (ad-watchlist)、能力覆盖、环境与凭证、关键行为规则 | 2 | 1 | 0 | 公共环境抽取；保留专项功能 |
| [utools-plugin-dev](../../../.agents/skills/utools-plugin-dev/SKILL.md) | uTools 插件应用开发、官方文档依据、规则优先级、工作流程 | 37 | 14 | 4 | 合并与官方文档依据重复的说明 |
| [utools-plugin-selfcheck](../../../.agents/skills/utools-plugin-selfcheck/SKILL.md) | uTools 插件自查、1. 输入与边界、2. 红线与判定、3. 审查清单 | 13 | 11 | 5 | 删除工具调用次数规定，保留只读边界 |
| [wb-handoff](../../../.agents/skills/wb-handoff/SKILL.md) | 任务交接与过程记录、一、定位任务目录、二、process：每个阶段一份过程结论、三、handoff：什么时候写 | 4 | 5 | 7 | 保留，待按实际任务进一步核验 |
| [wb-router](../../../.agents/skills/wb-router/SKILL.md) | 工作台入口与路由、一、建立上下文、二、路由、三、开发类需求的硬路由 | 3 | 4 | 6 | 入口保留触发区别，细则引用 wb-handoff |
| [wb-skill-refactor](../../../.agents/skills/wb-skill-refactor/SKILL.md) | skill 族群阶段化重构、什么时候需要重构、重构六步、踩坑 | 5 | 13 | 9 | 保留，待按实际任务进一步核验 |
| [wb-wechat-anti-revoke](../../../.agents/skills/wb-wechat-anti-revoke/SKILL.md) | 微信防撤回补丁、本机位置、安装或修复、版本适配 | 0 | 5 | 0 | 保留，待按实际任务进一步核验 |
| [wb-wechat-local](../../../.agents/skills/wb-wechat-local/SKILL.md) | 本机微信聊天查询与总结、固定边界、查询流程、辅助回复聊天 | 7 | 3 | 3 | 保留，待按实际任务进一步核验 |
| [xhs-tools-content-research](../../../.agents/skills/xhs-tools-content-research/SKILL.md) | 小红书内容研究与预发布、工具分工、研究步骤、预发布准备 | 5 | 4 | 0 | 保留，待按实际任务进一步核验 |
| [yupi-skill](../../../.agents/skills/tools-yupi-perspective/SKILL.md) | 程序员鱼皮 Skill、核心工作流、回答模式（按问题类型切换）、核心判断规则（简版，详见 identity.md） | 0 | 0 | 5 | 保留，待按实际任务进一步核验 |
| [tools-ima/knowledge-base](../../../.agents/skills/tools-ima/knowledge-base/SKILL.md) | Knowledge Base (知识库)、接口决策表、写入类工作流、── Step 1: preflight-check.cjs（原始文件预检） ── | 7 | 10 | 1 | 保留，待按实际任务进一步核验 |
| [tools-ima/notes](../../../.agents/skills/tools-ima/notes/SKILL.md) | Notes (笔记)、接口决策表、⚠️ 新建 vs. 追加 — 行为规则、图片写入 | 7 | 7 | 3 | 保留，待按实际任务进一步核验 |

## 处理依据与保留的边界

- 写作入口原有分级阈值、标点禁令、固定四层报告与强行添加情绪等要求重复且易改变原意；保留用户原有的方言风格、技术比喻、有效对比、事实和作者观点等判断。保留原工具权限声明和触发词。参考资料中的旧绝对化措辞改为历史例子，不能覆盖入口规则。
- 星耀六项的脚本确实读取进程内四个 AD_* 环境变量；不同于 API 示例直接读取私有 JSON。共同说明保留这个区别、自选股离线模式和 ETF 的 jinja2，并提供仅传入子进程的示例。各专项计算、参数、范围和入口保留。
- 文章图解与白板图分别承担通用图解/素材选择与可复用白板视觉规范；视频两个入口的渲染链不同。uTools 开发与自查的动作及只读边界不同，均保留。
- uTools 自查中“每个响应只发一个工具调用”属于与平台有关的执行形式，不影响静态检查或安全边界；删除该条。

## 补充正文复核

- 两轮独立只读复核分别检查内容、开发、投资、影音、微信、uTools 与工作台入口，逐项识别独有职责和安全边界；六项星耀专项另对照脚本读取方式。复核结果支持保留所有现有入口。详细文字逐句消融及下游行为仍需后续验证。
- `utools-plugin-dev` 的架构章节删除两句与上方官方文档规则重复的说明，保留不得以浏览器自动化替代 uTools 行为验证的更具体规则。
- `wb-router` 保留新建、进入、只进入时等待和显式切换的区别，将重复的建档及绑定细则指向 `wb-handoff` 原有规则。
- 复核发现内容发布与排版、数据库只读规则、HTML 模板及 IMA 凭证说明也存在局部重叠；它们包含不同授权、业务环境或素材目的地，本轮保留，后续须结合实际任务及修改前状态逐条核验。

## 验证与限制

- 独立只读复核按五个正反场景检查写作入口：作者观点、人物方言、真实对比、入门比喻与技术精度、禁止编造数字；发现英文触发的表达不够清楚后已补充。该复核不是盲态前后对照。
- 独立只读复核检查六个星耀脚本对环境变量的读取、引用、ETF 附加依赖及自选股离线边界；发现缺少子进程示例后已补充。使用临时虚构凭证和本地子进程验证字段传递、环境继承及参数，不连接服务。
- 命名检查的正反例测试通过；完整 make check 仍报告既有的 2 项命名问题和 12 条失效链接。未安装依赖、连接真实星耀服务、执行真实数据操作。
- 完整 no-prose 盲态消融要求不同条件的清洁提交和跨厂商评判；本轮没有提交，亦未做跨厂商评判。此前未逐句分类的正文仍需按实际优先级复核，不用推测做大规模删除。
- 可用 `git show HEAD:.agents/skills/tools-natural-writing/SKILL.md` 查看本轮前的已跟踪版本；本轮修改前已核对该文件无暂存或工作区差异。uTools 自查文件原本未跟踪，本次只删除一行，其余既有内容保留。
