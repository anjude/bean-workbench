# 任务登记

## 热任务

### 长期日常任务

| 任务 | 目录 | 资源范围 | 状态 |
| -- | -- | -- | -- |
| QBK1 投资日常 | `task/daily/QBK1_investment/` | 使用 `finance-tools-investment`，维护仓位、估值档位和权利金流水 | 美股日报每天上海时间 22:50 |
| QAQ1 健身与睡眠日常 | `task/daily/QAQ1_health-sleep-sell-put/` | 训练、睡眠与恢复 | 保留训练提醒和训练打卡 |
| QB81 鹅懂个啥日常 | `task/daily/QB81_gknow/` | `business-repo/uni-gknow` 的日常反馈、体验优化、缺陷修复与维护 | 功能埋点首版已实现，test 库已建表，待部署与微信端对账 |
| QBF1 鹅懂个啥内容维护 | `task/daily/QBF1_gknow-content-maintenance/` | `business-repo/uni-gknow` 的测试、副本内容、素材备份、环境配置与预览记录 | 任务已建立，待指定维护对象 |
| 工作台日常维护 | `task/workbench/` | 工作台文档、任务索引、知识库、skills 与脚本的日常维护；专项任务另行建档 | 长期维护中 |

### 专项任务

| 任务                   | 目录                                                   | 资源范围                                                                                                | 状态  |
| -------------------- | ---------------------------------------------------- | --------------------------------------------------------------------------------------------------- | --- |
|                      |                                                      |                                                                                                     |     |
| QCG1 大鹅便签重构 | `task/dev-flow/QCG1_utools-superone-refactor/` | `business-repo/utools-superone` | 桌面布局、清单跳过与主题设置已推送，待实机验证 |
| QCD2 鹅懂个啥用户管理 | `task/dev-flow/QCD2_gknow-user-management/` | 共用用户表、两端管理面板 | test 库已迁移，本机接口与两端构建通过，待远程部署和真机验收 |
| QCC1 鹅懂个啥产品重构 | `task/dev-flow/QCC1_gknow-redesign/` | `business-repo/uni-gknow` 产品定位、功能取舍与 UI 重构 | 每日一问已推送，本机服务连 test 验证通过，小程序已构建，待测试环境部署及微信验收，未发布 |
| 工作台管理界面 | `task/dev-flow/QBL2_workbench-admin-ui/` | 工作台级可扩展图形应用 `tools/media-workbench/`；包括自媒体生产模块与关注人物公开动态/持仓披露跟踪模块；方案见任务 `plans/` | 自媒体模块进行中；关注动态方案待确认 |
| Backend Superone 提供 MCP 服务 | `task/dev-flow/QB71_backend-superone-mcp/` | `business-repo/backend-superone`，公开安装链接、微信小程序扫码、Agent 授权与私有 Skill 云同步 | 组织与公开 Skill 已完成本地实现、test 库迁移和集成验证；远端部署及真实客户端验收待执行 |
| Superone 首页 UI 改版 | `task/dev-flow/QB85_superone-homepage-ui/` | `business-repo/uni-superone`（首页改版已按用户要求撤回，撤回提交 `91176ba` 已推送） | 已撤回 |
| 鹅懂个啥可配置测试 | `task/dev-flow/QB84_gknow-configurable-assessment/` | 后端测试配置与发布、小程序通用模板、投资方式首测及公众号入口 | 开发迭代中，Go 与微信小程序编译通过；test 库表已创建，待真实接口联调 |
| 鹅懂个啥副本配置化 | `task/dev-flow/QB82_gknow-story-config/` | 后端副本管理状态与不透明 JSON 存取；前端定义内容结构、解析与播放；现有故事迁移 | 首版实现、test 建表及 8 篇草稿导入完成；待部署和微信端预览 |
| 鹅懂个啥大转盘配置化 | `task/dev-flow/QB91_gknow-wheel-config/` | `business-repo/uni-gknow` 大转盘与 `business-repo/backend-superone` 后端配置托管；wheel 与 option 两表；option 单条/批量写入；`where-to-go` 使用筛选优先模式并可扩展全国/全球地点 | 后端/小程序实现、test 建表及 3 盘 202 项配置导入完成；后端 QB91 代码已在 release；契约与小程序提交已推送；live 表结构已创建并从 test 同步 3 个转盘、202 条选项；微信平台代码版本 0.1.1 已上传，待公众平台提交审核并发布 |
| 疯狂大鹅微信小游戏项目（原方向） | `task/dev-flow/QB12_gknow-minigame/` | `business-repo/crazy-goose`（Cocos Creator 微信小游戏客户端），后端用 `backend-superone` | 方向重选中；人生模拟与 1in8b 复刻的历史实现保留，当前讨论转入 QBE1 |
| 鹅游戏方向重选 | `task/dev-flow/QBE1_gknow-game-direction/` | 「疯狂大鹅」产品方向、`business-repo/crazy-goose` 现状评估；与 `QB12_gknow-minigame` 互链 | 进行中：本地对战 MVP 已构建，最新基地布局、音效及难度待试玩验收 |
| 鹅懂个啥公司副本 | `task/dev-flow/QB11_gknow-company-copy/` | `business-repo/uni-gknow`（复用现有副本组件讲述真实公司特殊事件；候选清单已整理，首发选题待确认） | 进行中（任务已建立） |
| 鹅懂个啥「大鹅快划」双人小游戏 | `task/dev-flow/QBG1_gknow-goose-dash/` | `business-repo/uni-gknow`（五赛道队伍对抗，机器人练习与好友对战，现新增独立 Three.js 分包试玩入口） | 保持 v10 房间可续用；非房主只有准备操作，房主只有开始操作（对手准备后可开始）；缺失准备名单按未准备初始化；待类型检查、小程序构建和双客户端微信验收 |
| 鹅的默契大作战优化 | `task/dev-flow/QBJ1_gknow-matching-game/` | `business-repo/uni-gknow`「鹅懂个啥」小程序；与 `task/daily/QB81_gknow/` 日常上下文关联 | 通过规则与热选项已实现并构建通过，待微信双客户端验收 |
| 豆流便签小程序开发 | `task/dev-flow/QBQ1_douliu-notes-miniprogram/` | `business-repo/uni-superone`（豆流便签微信小程序检查清单执行页） | 进行中：按钮已在微信开发者工具显示；点击保存与执行记录需用测试清单继续验收 |

## 冷任务

| 任务 | 目录 | 资源范围 | 状态 |
| -- | -- | ---- | -- |

## 已归档开发任务

| 任务 | 归档目录 | 资源范围 | 归档时状态 |
| -- | -- | -- | -- |
| 本机微信聊天读取与总结 | `task/archive/dev-flow/QAV2_wechat-local-chat/` | `wb-wechat-local`、本机微信数据源、指定群聊/联系人/关键词和时间范围的只读查询 | 本机读取器已配置；部分消息分片密钥仍待补齐 |
| Superone 多仓规则完善      | `task/archive/dev-flow/Q6E1_superone-workbench-migration/` | `business-repo/` 路由、Superone skills、协议仓路径、知识库索引                                                     | 进行中 |
| uni-carbon-space 接入  | `task/archive/dev-flow/Q6E2_uni-carbon-space-onboarding/`  | `business-repo/uni-carbon-space`、uni 路由、品牌特化 skill、知识库索引                                            | 进行中 |
| beannote 日常维护 | `task/archive/dev-flow/QAH2_beannote-daily/` | `task/beannote` 主题与 `.agents/skills/bn-tools-*` 辅助编辑、排版、发布工具维护 | 进行中 |
| beannote 内容生产平台 | `task/archive/dev-flow/QAO3_beannote-source-collector/` | 工作台 `tools/source-collector/`、`tools/source-collector-extension/`、`hr video`、`hr collect`、`hr models`、`source/collected/`；beannote 消费来源包 | 视频完整下载已接入，YouTube 英文平台字幕已实际归档；真实插件 ZIP 闭环待样本 |
| Superone 后端重构（下线老功能） | `task/archive/dev-flow/Q9R1_superone-backend-refactor/`    | `business-repo/backend-superone`、`release-260927` tag、`version/release-260927` 分支                   | 进行中 |
| backend 日常开发 | `task/archive/dev-flow/QA91_backend-daily/` | `business-repo/backend-superone`（日常需求方案、开发与验证上下文） | 进行中 |
| Superone 前端开发（模块与主题） | `task/archive/dev-flow/Q9U1_superone-frontend/`            | `business-repo/uni-superone`、`backend-superone`（近期任务、物品；三态主题方案待确认；release 分支） | 进行中 |
| Superone 前端模块设计（主题/清单/计划/物品/扩展） | `task/archive/dev-flow/QA21_superone-modules/`  | `business-repo/uni-superone`（扩展入口、系统与签到按钮已实现；type-check/build 待验证） | 进行中 |
| uni-superone 日常优化 | `task/archive/dev-flow/QA71_uni-superone-daily-optimization/` | `business-repo/uni-superone`（持续收纳日常体验、交互、样式与维护优化） | 进行中 |
| Topic 记录嵌套（log 的 log，parent_log_id） | `task/archive/dev-flow/QA23_topic-log-nesting/` | `business-repo/backend-superone`、`business-repo/frontend-contracts`                                  | 已完成 |
| 前端引入子日志（跟进，记录详情页） | `task/archive/dev-flow/QA22_superone-sub-log/`  | `business-repo/uni-superone`、`business-repo/frontend-contracts`                                      | 进行中 |
| topic 模块 P0 闭环（增删改 + 级联删除） | `task/archive/dev-flow/QA31_topic-crud/` | `business-repo/backend-superone`（删除逻辑）、`business-repo/uni-superone`（编辑页、记录详情页、首页面板长按） | 进行中 |
| uTools 发布与契约检查改造 | `task/archive/dev-flow/QA73_utools-release-contract-checks/` | `business-repo/utools-superone`、`business-repo/frontend-contracts`（只读消费）、发布门禁与工作台方案记录 | 进行中 |
| uTools Superone 重构 | `task/archive/dev-flow/QA72_utools-refactor/` | 一级辅助文件精简、死文件清理、Topic 页面 UI/UX 与通用右键菜单 | Topic 页面第一版已实现，待后续验收 |
| uTools Bean Option 日常维护 | `task/archive/dev-flow/QAF2_utools-bean-option-daily/` | `business-repo/utools-bean-option`（桌面端、插件端与本地工具的日常维护） | 货币列表缓存已修复，待 uTools 实机验收 |
| 鹅懂个啥恋爱副本 | `task/archive/dev-flow/QAV1_gknow-love-copy/` | `business-repo/uni-gknow`（探索 tab 独立入口与目录；首发恋爱速通剧本） | 已改为 28 幕短场景并补齐背景，编译通过，待体验反馈 |
| 鹅懂个啥小红书图片工坊 | `task/archive/dev-flow/QAA1_gknow-content-studio/` | Canvas 模板排版与 AI 画面生成；公开内容研究工具在 `tools/xhs-research/`，操作流程由 `xhs-tools-content-research` 承接 | 本地网站 MVP 已运行，生图服务待配置 |
| 鹅懂个啥产品宣传样片 | `task/archive/dev-flow/QAF1_gknow-product-video/` | 转盘宣传样片、渲染工程与审片记录 | 样片待反馈 |
| 鹅懂个啥原日常开发 | `task/archive/dev-flow/QA92_gknow-daily/` | 既有方案、过程、交接及待验收记录 | 保留原档；新日常事项走 `task/daily/QB81_gknow/` |

## 已归档工作台专项

| 任务 | 归档目录 | 归档时状态 |
| -- | -- | -- |

## 路由提示

- 提到原始素材库或 `local-source`：先读 `source/README.md`，原始文件不直接修改。
- 提到工作台日常维护、零散修补或例行检查：进入固定上下文 `task/workbench/`；已归档专项可按登记路径恢复，有独立目标的新专项仍使用独立任务目录。
- 提到查找或总结本机微信聊天记录：使用 `.agents/skills/wb-wechat-local/`，任务上下文见 `task/archive/dev-flow/QAV2_wechat-local-chat/`；按指定会话和时间范围只读查询。
- 提到 macOS 微信防撤回、安装/修复 WeChatIntercept 或补丁升级失效：使用 `.agents/skills/wb-wechat-anti-revoke/`；先备份对应 build，再安装并核验运行时 hook。
- 提到健身、训练或睡眠：进入 `task/daily/QAQ1_health-sleep-sell-put/README.md`。
- 提到个人投资、美股期权、仓位或投资日报：进入 `task/daily/QBK1_investment/README.md`，使用 `finance-tools-investment`。
- 提到其他长期日常事项、持续跟进或非代码日常工作：先查 `task/daily/README.md` 与对应 daily 任务；专项开发按需衍生或转入 `task/dev-flow/`，并保留双向索引。
- 提到「鹅懂个啥」「gknow」或新娱乐小程序初始化：业务仓为 `business-repo/uni-gknow`，产品讨论先读并遵循 `business-repo/uni-gknow/docs/产品定位.md`，用户管理见 `task/dev-flow/QCD2_gknow-user-management/README.md`，整体重构见 `task/dev-flow/QCC1_gknow-redesign/README.md`；功能反馈、体验优化和缺陷进入 `task/daily/QB81_gknow/README.md`，内容维护进入 `task/daily/QBF1_gknow-content-maintenance/README.md`；开发与生产统一使用 `release` 分支。
- 维护鹅懂个啥测试或副本的题目、故事、配置和图片：进入 `task/daily/QBF1_gknow-content-maintenance/README.md` 并使用 `tools-content-maintenance`；本地内容与素材备份入口为 `business-repo/uni-gknow/docs/content/README.md`。
- 提到「鹅懂个啥副本配置化」「副本 JSON 由后端托管」：进入 `task/dev-flow/QB82_gknow-story-config/README.md`，后端只管理副本记录、权限、版本及发布，内容结构由前端定义。
- 提到「鹅懂个啥大转盘配置化」「大转盘放后端配置」：进入 `task/dev-flow/QB91_gknow-wheel-config/README.md`，业务仓为 `uni-gknow` 与 `backend-superone`。
- 理财副本面向不熟悉A股的新人：用具体公司、人物与事件经过讲故事，首次出现的术语随情节解释；不能把事件名当作已知背景后直接点评。阅读端不出现字幕、研究或核对备注，编辑资料留在任务目录。
- 提到「疯狂大鹅」新方向、鹅游戏方向重选：进入 `task/dev-flow/QBE1_gknow-game-direction/README.md`；原人生模拟小游戏实现与历史方案见 `task/dev-flow/QB12_gknow-minigame/README.md`，仓库为 `business-repo/crazy-goose`。
- 提到既有「疯狂大鹅」人生模拟代码、历史界面方案或原方向验收：进入 `task/dev-flow/QB12_gknow-minigame/README.md`；如需继续开发原方向，先确认是否恢复该方向。
- 提到小红书内容研究、采集公开笔记或预发布准备：调用 `xhs-tools-content-research`，生产上下文见 `task/archive/dev-flow/QAA1_gknow-content-studio/`。

- 开发流程入口：`dev-flow` 是开发流程唯一入口，按 00 任务初始化 / 01 需求沟通 / 02 功能与系统设计 / 03 开发迭代 / 04 部署总结交接推进；细则按需读取 references，独立能力使用 `dev-flow-tools-*`。`bn-*` 是内容工具，`wb-*` 是工作台基建。完整清单见 `AGENTS.md`。
- 提到 `backend-superone`、`uni-carbon-space` 的需求改动：先走 `dev-flow`；按需读取需求、设计、后端、前端、验证 references，方案落任务目录 `plans/` 下的独立文档，并由任务 README 索引。
- 提到 `superone` 的分支推进、项目约定、命令速查：走 `dev-flow-tools-repo`；数据库只读排查走 `dev-flow-tools-db-query`。
- 提到软件产品介绍片、功能样片、版本更新宣传片：先定位产品仓与任务目录，再走 `dev-flow-tools-product-video`。
- 提到把 SRT 字幕转成白板手绘动画、逐笔讲解视频：使用 `tools-srt-whiteboard-animation`；成片默认没有字幕叠字或音轨。
- 提到 `superone`：优先查看 `business-repo/` 下的相关业务仓，再结合具体需求选择后端、前端或协议仓。
- 提到 Superone MCP 客户端安装、扫码授权或私有 Skill 同步：使用 `superone-mcp-install`；服务端开发走 `task/dev-flow/QB71_backend-superone-mcp/`。
- 用户以「so」唤起，或要求通过 Superone MCP 上传 Skill、查询近期任务、创建或执行清单：使用 `tools-superone`；上传前先查同名 Skill，更新必须明确授权。
- 提到 `uTools Bean Option`、`utools option` 或 `utools-bean-option` 的日常维护：进入 `task/archive/dev-flow/QAF2_utools-bean-option-daily/`，业务仓为 `business-repo/utools-bean-option`。
- 提到 `uni-carbon-space`、`carbon`：优先路由到 `business-repo/uni-carbon-space`，并在开发流程中读取 Carbon 品牌 references；SVG 资产按需调用 `dev-flow-tools-svg-assets`。
- 提到 `frontend-contracts`、`OpenAPI`、`契约`：优先路由到工作台下的 `business-repo/frontend-contracts`。
- 提到 `beannote`、`豆小匠 Note`、`理财自媒体`、`内容创作`、`选题池`、`文章复盘`：内容主题路由到 `task/beannote/topics/`，新建或在新会话中继续选题时按目录名自动绑定并改名，选题不登记开发任务；发布工具等日常开发维护路由到 `task/archive/dev-flow/QAH2_beannote-daily/`，可复用代码在 `.agents/skills/bn-tools-*/scripts/`，主题产物在 `task/beannote`。辅助编辑与长期写作规则维护统一走 `bn-tools-edit-flow`，排版走 `bn-tools-format-flow`，素材上传、草稿箱和按授权发布走 `bn-tools-publish-flow`。
- 提到工作台管理界面、自媒体工作台、关注人物动态/持仓披露跟踪或扩展管理模块：进入 `task/dev-flow/QBL2_workbench-admin-ui/README.md`；图形界面项目位于 `tools/media-workbench/`，方案见任务 `plans/`。
- 提到 `便签`：先查热任务和知识库；如果没有明确业务仓，不要直接改业务仓，先定位需求归属。
- 提到 `handoff`、`交接`、`收工`、`下次继续`、`切新会话`：走 `wb-handoff`，在任务目录的 `handoff/` 下写 `YYMMDD-HHMM_{slug}.md`；每个 `task/{任务编号}_{主题}/` 目录都应带一个 `handoff/`。handoff 文件名前缀仍用时间戳，不使用任务编号。
- 提到 `工作台`、`skill`、`知识库`、`自进化`：默认只改工作台根级目录。
- skill 实体在 `bean-workbench/.agents/skills/`，由工作台 git 跟踪，工作台的 `make commit` 能带走；`~/.agents` 是指向它的外链，其他项目经它读到同一套 skill。详见 `AGENTS.md` 的「跨项目共享」。
- 工作台文档位置：说明类在 `docs/`（平铺），模板与工作流在各 skill 的 `references/`，知识内容与知识库规范在 `kb/`，任务、痛点和上下文记录在 `task/`。
- 主开发环境是 macOS（Apple Silicon），没有 `pwsh`（`brew` 有，装在 `/opt/homebrew/bin/brew`）；结构检查走 `make check`（Python 脚本），不要写 PowerShell 命令。平台差异与业务仓 Windows 脚本的绕法见 `dev-flow-tools-repo`。

- 提到源信息获取、视频字幕采集或 `hr collect`：实现入口为 `tools/source-collector/`，插件为 `tools/source-collector-extension/`，复用 `task/archive/dev-flow/QAO3_beannote-source-collector/`；beannote 只消费来源资料。
- 提到鹅懂个啥公司副本或公司特殊事件改编：进入 `task/dev-flow/QB11_gknow-company-copy/README.md`；复用现有副本组件讲述公司事件；候选清单见 `task/dev-flow/QB11_gknow-company-copy/plans/公司事件候选.md`，选定后核验事实并设计剧本。
- 提到「鹅的默契大作战」优化：进入 `task/dev-flow/QBJ1_gknow-matching-game/README.md`；这是「鹅懂个啥」小程序玩法，业务仓为 `business-repo/uni-gknow`，先确认具体入口、问题和优化目标。
