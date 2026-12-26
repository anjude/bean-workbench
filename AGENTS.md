# AGENTS.md

## 命名原则

`wb` 基建 skill 继续按能力命名；`dev-flow` 的唯一流程入口直接使用族群名 `dev-flow`，不保留阶段编号。此后新增的独立工具 skill 统一命名为 `tools-{能力}`；现有 `{族群前缀}-tools-*` 暂时保留原名，按需迁移。

Agent 指南文件和相关文档使用中性、通用名称，优先使用 `AGENTS.md` 与 `.agents/skills/*`；除非文件明确服务于某个平台，否则避免带工具或平台品牌的名称，保持工作台在不同 Agent 运行时之间可移植。skill 目录名、`SKILL.md` 的 `name` 字段、文档引用三者保持一致。

默认格式：

```text
dev-flow                                    dev-flow 族的唯一流程入口
{族群前缀}-{阶段号}{阶段内序号}-{能力后缀}    阶段入口或阶段能力
tools-{能力后缀}                             新增的可独立调用工具能力
{族群前缀}-tools-{能力后缀}                  已有工具能力（保留）
{族群前缀}-{能力}                             wb 族固定能力
```

编号格式与约束：

1. 族群前缀必填，小写英文连字符。
2. 四位编号拆为两个两位段；一般开发流水线中前两位是阶段号，后两位是阶段内序号，`00` 留给阶段入口，`01` 起为具体能力。
3. `dev-flow` 采用单入口例外：唯一流程 skill 直接命名为 `dev-flow`，它编排完整生命周期；具体流程细则按需放在该 skill 的 `references/`，不独立触发。`00` 至 `04` 表示任务过程阶段，不再对应多个阶段 skill。
4. 此后新增独立、可单独调用的能力使用 `tools-{能力后缀}`，不占流程阶段号；现有 `{族群前缀}-tools-*` 保留原名，不因规则变更自动重命名。阶段执行细则和特化约束不因内容独立就拆成 tools。
5. `wb-*` 是固定例外，不编号，直接用 `wb-{能力}`；新增时与已有能力语义重叠则合并。
6. 统一使用小写英文和连字符，不使用工具品牌、Agent 品牌、仓名或个人化命名，除非文件明确服务于平台适配层。
7. 新增阶段能力先定阶段，再追加阶段内序号，不插队、不复用退役编号。确需插入时，重排后续编号并同步 `SKILL.md`、所有活跃文档引用和 `script/check-workbench.py`。
8. 多阶段都会调用、又不专属任一阶段的通用能力按需放入 `tools-*`。技能数量要收敛：总是连续执行的小 skill 合并为流程入口下的章节或 references；单个文件超过 300 行再考虑按需拆分。
9. 业务仓中稳定可复用的 skill 应迁入 `.agents/skills/`，按族群规则命名，并移除平台或个人品牌色彩。

族群划分：

- `tools-*`：此后新增的独立工具能力，以能力命名，可跨任务调用。
- `dev-flow-*`：一次需求从任务初始化、需求沟通、功能与系统设计、开发迭代到部署交接的开发流程；唯一入口 skill 按需加载阶段 references，独立能力放 tools。
- `bn-*`：beannote 内容工具能力。内容决策质量由用户掌握，不建立替用户做内容取舍的固定流水线。
- `finance-tools-*`：个人理财与投资分析能力，覆盖仓位健康、事件与候选比较、日报及用户报送记账；不包含自动交易。
- `xhs-tools-*`：小红书公开内容研究与预发布准备；专属平台适配能力允许使用平台名作为族群前缀。
- `superone-*`：面向 Superone MCP 服务的客户端接入与私有 Skill 同步；仅用于明确服务于 Superone 平台的接入能力。
- `wb-*`：工作台路由、维护和交接等固定基建能力，不划分阶段。

`dev-flow` 生命周期按推进顺序划分：

| 阶段 | 含义 | 主要产物 |
| --- | --- | --- |
| `00` | 任务初始化 | 任务 README、handoff/process 目录、任务登记 |
| `01` | 需求理解与沟通 | 已对齐的需求范围和约束 |
| `02` | 功能与系统设计 | 可执行方案与验收标准 |
| `03` | 开发与迭代 | 实现、检查/预览、反馈修订及过程记录 |
| `04` | 部署、总结与交接 | 部署验收、落地记录、handoff |

阶段按需求裁剪；方案确认后进入开发，实现阶段可基于用户反馈循环。业务逻辑变化时回到需求或设计阶段。

`bn` 按用户交互回合划分：内容线不是流水线。内容能力边界是「这件事是什么」「这次讲哪些点」「怎么讲给人听」；上一层不替下一层做决策。内容质量判定权在用户手上，工具只辅助整理、表达、排版和发布，不替用户作内容取舍；不建立替用户做内容取舍的固定流水线。

## 实践规则

- `dev-flow` 只由 `dev-flow` 作为入口触发；各阶段具体规则按改动范围从 `references/` 读取。
- 工具 skill 只承载可独立触发的能力，如仓库上下文、只读数据库查询、SVG 资产制作和 SRT 白板动画；一般影片制作使用平台适配 Skill `lemo-opuscar`；后端/前端实现与整体验收均属于开发流程 references。
- 阶段 references 的拆分以按需加载为准，不要求阶段一一对应一个文件；同一连续能力应放在一起，便于一次读取后执行。
- `dev-flow` 族群应保持入口、细则、工具边界清楚；不得在 `wb-router` 或其他活跃路由文档中继续派发已删除的阶段 skill。

## 当前 skill 清单

### 通用工具

| Skill | 职责 |
| --- | --- |
| [tools-image-upload](.agents/skills/tools-image-upload/SKILL.md) | 通过后端上传本地图片并获取 HTTPS URL，按用途核验目标端访问 |
| [tools-content-maintenance](.agents/skills/tools-content-maintenance/SKILL.md) | 鹅懂个啥每日一问题库、测试、副本内容与素材维护，项目内备份、预览及按授权更新 |
| [tools-backend-auth](.agents/skills/tools-backend-auth/SKILL.md) | 按授权读取 backend-superone 环境配置，短时签发 JWT 并安全调用 test/live API |
| [tools-ima](.agents/skills/tools-ima/SKILL.md) | 管理 IMA 笔记和知识库；凭证从本机环境变量或权限受限的配置文件读取 |
| [tools-munger-perspective](.agents/skills/tools-munger-perspective/SKILL.md) | 按用户要求，结合公开案例和来源提供芒格视角的思考参考 |
| [tools-wechat-article-reader](.agents/skills/tools-wechat-article-reader/SKILL.md) | 读取公众号文章及正文图片；直读失败时可按授权使用得到大脑剪藏 |
| [tools-weixin-docs](.agents/skills/tools-weixin-docs/SKILL.md) | 只读检索微信官方开发文档与 FAQ，回答附官方链接 |
| [tools-music-generation](.agents/skills/tools-music-generation/SKILL.md) | 本机生成歌曲、说唱和背景音乐 |
| [tools-personal-insight](.agents/skills/tools-personal-insight/SKILL.md) | 个人咨询与画像、优势探索、工作和心理状态复查、行动跟踪 |
| [tools-personal-todos](.agents/skills/tools-personal-todos/SKILL.md) | 管理本机个人待办并生成每日计划 |
| [tools-srt-whiteboard-animation](.agents/skills/tools-srt-whiteboard-animation/SKILL.md) | 将 SRT 字幕制作成白板动画 MP4；按需加入旁白和同步字幕 |
| [tools-whiteboard-illustration](.agents/skills/tools-whiteboard-illustration/SKILL.md) | 生成暖米黄纸底的白板风格封面与插图，并提供动画共用的视觉规范 |
| [tools-editable-diagrams](.agents/skills/tools-editable-diagrams/SKILL.md) | 创建、修改、检查和导出可编辑 draw.io 图，技术方案按既有模板绘制 |
| [tools-article-illustration](.agents/skills/tools-article-illustration/SKILL.md) | 按需选择画风、制作文章图解与生图提示词，beannote 默认白板规范优先 |
| [tools-html-document](.agents/skills/tools-html-document/SKILL.md) | 编写和离线检查正式评审 HTML，提供通用与技术方案模板 |

### 平台开发适配

| Skill | 职责 |
| --- | --- |
| [utools-plugin-dev](.agents/skills/utools-plugin-dev/SKILL.md) | 按 uTools 官方文档开发和维护插件应用；保留官方要求的 Skill 名称 |
| [utools-plugin-selfcheck](.agents/skills/utools-plugin-selfcheck/SKILL.md) | uTools 插件上架前的只读审核检查；平台适配能力保留平台名称 |

### 视频制作

| Skill | 职责 |
| --- | --- |
| [lemo-opuscar](.agents/skills/lemo-opuscar/SKILL.md) | 使用 Lemo-Opuscar 风格库制作代码绘制的短片、讲解片、动画或宣传片；上游文档与渲染依赖按需获取 |

### dev-flow 开发流程

| 类型 | 名称 | 职责 |
| --- | --- | --- |
| 流程入口 | `dev-flow` | 任务初始化、需求沟通、功能与系统设计、开发反馈循环、部署总结与 handoff；按改动范围读取下方 references |

阶段 references 按需加载，完整目录和维护规则见 [`dev-flow/references/README.md`](.agents/skills/dev-flow/references/README.md)：

| 目录 | 职责 |
| --- | --- |
| `references/00-plan/` | 需求理解、沟通与功能/系统设计 |
| `references/01-backend/` | 后端领域、数据库、API、依赖注入与契约 |
| `references/02-frontend/` | 原型、状态矩阵、数据、页面、UX、Carbon 与样式 |
| `references/03-delivery/` | 整体验收、方案回填、部署与交付 |

工具层 `dev-flow-tools-*`，独立调用或由流程入口按需调用：

| Skill | 职责 |
| --- | --- |
| `dev-flow-tools-repo` | 多仓目录约定、技术栈、构建命令、分支推进与部署 |
| `dev-flow-tools-db-query` | 只读数据库排查与结构验证 |
| `dev-flow-tools-svg-assets` | SVG 图标与空状态资产制作 |
| [dev-flow-tools-ui-design](.agents/skills/dev-flow-tools-ui-design/SKILL.md) | 产品界面的视觉方向、交互预览、设计衔接与目标端验收 |

### bn 内容生产

在用三个工具 skill，脚本与参考资料随工作台版本管理；内容决策层的旧 skill 已归档（归档目录于 2026-10-17 删除）：

| skill | 职责 |
| --- | --- |
| `bn-tools-edit-flow` | 主题建档、按用户要求辅助编辑、事实与计算核对、长期写作规则维护；不预设内容骨架 |
| `bn-tools-format-flow` | 公众号 HTML、预览与封面处理；小红书逐页图文排版和导出 |
| `bn-tools-publish-flow` | 素材上传 → 草稿箱 → 按授权发布 → 状态查询与回执 |

两代内容 skill（2026-09-14 一代 8 个、2026-09-24 二代 2 个骨架）都停在同一类问题上：skill 一写细就变成流程，一变成流程 agent 就开始替用户做取舍（归类、排优先级、挑反转、替大纲定结构）。内容线的质量判定权在用户手上，这一点用 skill 框不住。

三个工具按需调用，不建立替用户做内容取舍的固定流水线。辅助编辑只落实当次创作要求；排版与发布管机械执行。标题、结构、风格与留删的质量判断仍归用户，不把 SEO 评分写成硬门槛。


### finance 理财分析

| skill | 职责 |
| --- | --- |
| [finance-tools-investment](.agents/skills/finance-tools-investment/SKILL.md) | 个人投资分析、事件前置的决策/阅读分层日报、仓位与周目标记账；真实规则与动态数据读取对应任务私有记录 |

### xhs 小红书内容工具

| skill | 职责 |
| --- | --- |
| [xhs-tools-content-research](.agents/skills/xhs-tools-content-research/SKILL.md) | 使用公开内容做小规模形式研究、保存人工挑选素材、整理预发布内容包；不自动公开发布 |

### 星耀数智金融数据工具

| Skill | 职责 |
| --- | --- |
| [tools-xingyao-api](.agents/skills/tools-xingyao-api/SKILL.md) | 查询星耀数智金融数据 API 与接口参数 |
| [tools-xingyao-announcement-analysis](.agents/skills/tools-xingyao-announcement-analysis/SKILL.md) | 搜索公告、下载 PDF 并转换为 Markdown |
| [tools-xingyao-etf-dca](.agents/skills/tools-xingyao-etf-dca/SKILL.md) | ETF 定投测算、历史回测与报告生成 |
| [tools-xingyao-factor-analysis](.agents/skills/tools-xingyao-factor-analysis/SKILL.md) | 单因子分析与多因子合成 |
| [tools-xingyao-fundamental-analysis](.agents/skills/tools-xingyao-fundamental-analysis/SKILL.md) | A 股基本面指标计算与分析 |
| [tools-xingyao-technical-analysis](.agents/skills/tools-xingyao-technical-analysis/SKILL.md) | A 股技术指标计算 |
| [tools-xingyao-watchlist](.agents/skills/tools-xingyao-watchlist/SKILL.md) | 管理本地自选股和分组并生成展示页 |

### Superone MCP 接入

| skill | 职责 |
| --- | --- |
| [superone-mcp-install](.agents/skills/superone-mcp-install/SKILL.md) | 微信扫码授权、Codex 远程 MCP 配置与只读验收；仅按用户要求同步私有 Skill |
| [tools-superone](.agents/skills/tools-superone/SKILL.md) | 通过 Superone MCP 管理任务、目标、主题记录、物品、清单、组织和 Skill；`so` 为唤起词 |

### wb 工作台基建

`wb` 族不用编号，直接 `wb-{能力}`：

| skill | 职责 |
| --- | --- |
| `wb-router` | 工作台入口与路由（建立上下文 + 业务仓路由 + 开发需求硬路由） |
| `wb-skill-refactor` | skill 族群入口、references 与工具层重构（定流程、收敛入口、按需拆 references、独立能力工具化、同步引用） |
| `wb-handoff` | 任务交接、任务目录/会话绑定、跨会话续接与提交前过程记录核对；开发流程的常规阶段记录由 `dev-flow` 推进 |
| `wb-wechat-local` | 从本机微信数据源按联系人、群聊、关键词和时间范围查询聊天内容并总结；不操作微信窗口、不上传原始聊天文件 |
| `wb-wechat-anti-revoke` | 在 macOS 上安装、检查和回滚微信防撤回 hook；安装前备份，避免重打包删除应用，并核验运行时 hook |

## 工作台入口

HR 插件是工作台唯一的快捷命令入口，命令清单为 `$hr:help`、`$hr:command`、`$hr:todo`、`$hr:capture`、`$hr:task`、`$hr:so`。源码与命令规则见 [`tools/hr-plugin/README.md`](tools/hr-plugin/README.md)。

- [工作台说明](README.md)
- [工作台介绍](docs/workspace.md)
- [自进化机制](AGENTS.md#自进化触发条件)
- [任务管理规范](task/README.md)
- [目标](AGENTS.md#目标)
- [知识库规范与条目模板](kb/README.md)

## 工作台规则

1. 工作台内的所有 `md` 文档，包括 `skill` 相关文档，统一使用中文；专业术语和业务术语可以保留英文。
2. 除非是明确的业务需求，否则不应该直接改动业务仓内容。
3. 工作台用于沉淀个人 `skill`、知识库、任务记录和脚本，并承担业务仓之间的全局路由、上下文聚合和跨仓编排职责。
4. 完成业务需求后，如果出现可复用经验、反复问题或意图识别失败，应反向优化工作台的 `skill`、知识库或脚本。
5. 新增或接入业务子仓时，必须先做工作台级整体检查：同步更新 `business-repo/` 索引、路由规则、相关 `skill`、任务登记和知识库入口；必要时补充专属工作流或沉淀记录，不能只加子模块不改工作台引用。
6. 明确要求新建任务时新建，要求进入或继续已有任务时复用；任务定位、会话绑定和其他情况按 [wb-handoff](.agents/skills/wb-handoff/SKILL.md#一定位任务目录) 执行。

## 用户等结果时的任务跟进

- 用户正在等结果的本机任务，由协调方复用指定的原任务会话，目标每 3–5 分钟复查一次；长耗时且用户没有在等时，按实际进展调整。
- 复查要看实际产物或执行证据。会话停了先查原因，在已授权范围内能恢复就及时推进；遇到审批或其他必须由用户处理的阻塞，只报具体步骤，不重复建会话或催同一事项。
- 实质性进展、需用户处理的阻塞和验收结论主动发到聊天；无变化不刷屏。完成或明确等待用户后，停止短间隔复查。

## 设计方案存放

- 新写的正式需求分析、PRD 审查、技术方案、架构/业务分析、测试设计与复盘等供人阅读评审的文档，默认放在任务 `plans/` 下，使用原生单文件 HTML；README、handoff、process、AGENTS、Skill 和规则文档继续使用 Markdown。只对新文档生效，旧 Markdown 不迁移。工作台 HTML 文档规则及模板见 `dev-flow/references/00-plan/solution-template.md`。
- 开发方案交付前的完整检查清单必须由子 Agent 独立执行；主 Agent 提供材料、修正问题并核验结论，不把清单检查交给用户。

## 定时任务

- 定时任务指令只指定要触发的 Skill 和入口。执行步骤、数据来源、输出格式和权限边界统一在 Skill 中维护。
- 每次执行都新开 Codex 聊天的定时任务，由对应 Skill 规定完成后置顶当次会话并核验结果。

## 面向读者的写作

- 默认用 ELI5 的方式和用户交流，用通俗中文先说结论和要做的事；必要的专业词第一次出现时顺手解释。用户要求深入时，再补充背景、原理和细节。保持内容准确，不把复杂问题讲得失真。
- 回答以现有证据和用户明确给出的分析前提为依据；允许在这些范围内作合理推论，并先直接给出当前可确认的判断。推论要用「根据当前配置」「在模型按规则执行的前提下」等必要定语标明依据，不把推论写成已观测事实。只说明会实质改变结论的证据缺口或不确定性，不罗列无关假设；关键前提不清且无法合理确定时，向用户求证。
- 分析、评审和复盘遇到会改变结论的关键前提时，先核对能自行查证的信息。涉及用户的意图、接受条件或判断依据，现有上下文无法确认时，直接问用户。需要交互确认时优先用弹窗问题框，每个问题对应一个具体决定或判断条件，例如「SOXX 跌到 120，你还愿意按 140 接股并持有 200 股吗？」。收到回答后继续完成判断；仍缺信息时，明确说明在什么条件下结论成立、条件不成立时结论如何变化。不能只列「待核」就结束。
- 先回答读者最关心的问题，再按理解顺序展开背景、原因、动作与影响；标题尽量表达结论或读者的问题。
- 句子写清谁做什么、对象发生什么变化。优先使用具体动词，避免连续堆叠抽象名词、压缩必要关系的生造短语。
- 产品界面文案优先说明内容、动作、范围或结果。不要为了营造氛围擅自加温柔抒情、人生感悟、拟人陪伴或空泛口号；沉浸感应由具体场景、内容节奏和交互产生，不靠「慢慢走进去」「开启一段旅程」这类通用引导句。
- 用户指出某种文案口吻不合适时，不用近义词继续同一套路；检查同一页面和同一功能里的标题、说明、提示、空态、结尾等同类文案，一起按用户偏好修正。
- 一段推进一个主要意思。因果、条件、转折和时间关系要明确写出；删重复信息，不为缩短篇幅删掉读者理解所需的台阶。
- 技术说明按需交代触发条件、系统动作、状态变化、可观察结果和失败处理，不强求每篇套同一模板。
- 交付前检查标题和段首：读者能否据此说出写的是什么、为什么重要、影响哪里？若不能，先调整信息顺序，再润色句子。

## 目录职责

- `.agents/local-config/`：本机配置、凭证及私有缓存的统一入口，已由 Git 忽略；按能力分子目录，配置说明和脱敏模板放在受版本管理的文档中。敏感文件权限 600、目录权限 700，不在日志中打印内容，不使用 `git add -f` 纳入版本管理。
- `.agents`：跨项目复用的 skill 实体目录，由工作台 git 做版本管理；模板、清单和工作流放各 skill 的 `references/`。home 目录下的 `~/.agents` 是指向它的外链，详见 [跨项目共享](#跨项目共享)。
- `docs/`：工作台介绍类文档，平铺不分层。
- `kb/`：业务仓、系统和公共知识沉淀，含知识库规范与条目模板。
- `task/`：工作台任务记录、热任务索引、上下文登记。
- `task/daily/`：长期日常事项的常驻上下文，可直接跟进非代码事项或小型连续开发；独立专项在 `task/projects/` 建档并互链。
- `script/`：工作台常用脚本。
- `tools/`：工作台通用可执行工具，包括来源采集器与浏览器插件；业务仓通过标准资料包消费。
- `source/`：共享原始素材入口；`source/local-source/` 只放不修改的本机原始素材，改造前先复制到任务或业务仓工作目录。
- `business-repo/`：业务仓集合，包含后端、前端、协议等独立仓；只在明确业务需求时改动。

## 跨项目共享

skill 实体就在工作台的 `.agents/skills/`，跟着工作台一起提交、一起回滚，不做独立仓库。`~/.agents` 是指向它的外链，其他 Agent 工具读 home 目录下的 `.agents` 就能拿到同一套 skill：

```bash
ln -s /Users/bean/workspace/bean-workbench/.agents ~/.agents
```

某个项目想在本仓目录里也看到，再建一条项目内链接 `ln -s ~/.agents /path/to/project/.agents`；摘除用 `rm /path/to/project/.agents`，**不要带尾斜杠**，否则会顺着链接删到实体。

三条约定：

1. 改 skill 就是改工作台文件，`make commit` 能带走，不需要单独提交；`make check` 会提示 `.agents/` 下有没有漏掉的改动。
2. 改动全局生效，所有读 `~/.agents` 的项目和工具都会看到最新版；只想在工作台内试的改动，用 `git stash push -- .agents` 暂存。
3. 接入约定写在 `.agents/README.md`，改链接机制时同步更新那份文档。

## 自进化触发条件

用户说「记住」「以后按这个来」或提出可复用的长期偏好、规则时，默认意思是写入工作台：根据内容更新 `AGENTS.md`、对应 skill、知识库或脚本，并在完成后告知写入位置。不要只依赖当前会话上下文或会话级记忆；只有用户明确要求「这次会话记住」「暂时记住」等范围时，才限于会话。

满足任一条件时，应考虑更新工作台沉淀：

1. Agent 连续两轮以上没有识别清楚用户意图。
2. 同一路径的操作、排错或验证问题多次复现。
3. 某个业务仓需求暴露出稳定可复用的流程、约束或知识。
4. 热任务需要更快路由到固定业务仓、文档或上下文。

更新优先级：先补 `task/registry.md`，再沉淀到 `kb/`，最后在稳定后升级为 `skill` 或脚本。

## Git 提交规范

所有 git 提交信息统一采用「**任务编号 描述**」格式，不用 Conventional Commits 前缀（feat/fix/refactor 等）。

```text
{任务编号} {描述}
```

- **任务编号**：所有独立任务目录、长期日常任务目录及 beannote 选题目录统一采用新版编号。独立任务使用 `task/projects/{任务编号}_{主题}/`，长期日常任务使用 `task/daily/{任务编号}_{slug}/`；beannote 选题使用 `task/beannote/topics/{任务编号}_{主题}/`。三者共用任务编号规则：3 位日期码加当日序号。年份取后两位对 36 取模后转一位 36 进制，月份和日期分别转一位 36 进制，字符集为 `0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ`；当日序号从 1 起转为不补零的 36 进制。例：2026-11-08 的日期码为 `QB8`，当天第 1、2、10 个任务编号分别为 `QB81`、`QB82`、`QB8A`。日期码每 36 年循环。历史 Git 提交信息保留原文，不重写提交历史。
- **描述**：一句话说明本次改动，简洁直述，不加标点结尾。
- 例：`QB81 移除flow模块`、`QB82 下线schedule老功能`。旧任务继续使用原编号提交，不回写历史。

约定：

1. 一条提交尽量只解决一个任务目录内的同一类改动；跨任务的改动拆开提交。
2. 任务编号必须存在对应的 `task/projects/{任务编号}_{主题}/` 或 `task/daily/{任务编号}_{slug}/` 目录；临时探索性改动可用最近的相关任务编号。新建任务时先检查当天已有编号，分配尚未使用的当日序号。
3. 需要多行补充细节时，首行写「任务编号 描述」，空一行后接正文，正文不强制首行格式。
4. 业务仓（如 `business-repo/backend-superone`）的提交同样遵守本规范；开发阶段未明确要求不提交、不推送。
5. 业务仓默认在 `release` 开发，`business-repo/backend-superone` 默认在 `dev` 开发。开始开发前检查当前分支；切到默认分支前核对并保留已有提交和未提交改动。用户明确指定其他分支时按指定执行，未指定时不新建任务分支。
6. 用户要求提交并推送某个仓库的代码时，默认覆盖该仓库所有待提交改动。涉及多个任务时按任务拆分提交；无法判断改动归属或提交范围时向用户确认，不默认只提交部分文件。

## 目标

形成个人可持续进化的 Agent 工作台，通过 `skill`、知识库、任务记录和脚本提高业务仓代码与文档产出效率。

验收标准：

- Agent 能通过 `wb-router` 进入工作台上下文。
- `task/registry.md` 能反映热任务和路由提示。
- 工作台结构能通过 `make check`（macOS 下直接可跑）。
- 新增业务经验能落到知识库、skill（含 `references/`）或脚本中的合适位置。

## pstack 子 Agent 模型

pstack 调用的所有子 Agent 默认使用 GPT-6.1 Terra（`gpt-6.1-terra`），推理程度为中等（`medium`）。仅适用于 pstack 子 Agent，主会话模型和推理设置保持不变。
