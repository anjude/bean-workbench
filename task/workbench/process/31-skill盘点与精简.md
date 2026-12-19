# Skill 盘点与小步精简记录

## 范围与方法

- 范围：`.agents/skills/` 的 41 个顶层 SKILL.md 与 2 个嵌套 SKILL.md；不包括插件缓存和业务仓。
- 职责和触发条件来自当前文件声明，嵌套文件按上级入口读取；字节数为本次修改后文件大小。
- 引用统计按名称精确匹配扫描 `.agents/skills/` 下 Markdown、根 AGENTS/README、`docs/workspace.md`、`task/registry.md` 和工作台命令 Markdown；同一顶层 skill 目录内部引用不计入外部引用。动态加载、别名与其他目录不在统计内。
- SKILL.md 合计：修改前 394,018 字节，修改后 393,559 字节；总条目数量未变化。
- 本次保留整个 skill、写入授权、安全边界和尚需判断的执行规则。

## 逐项清单

| Skill / 路径 | 字节 | 声明的职责与触发 | 外部引用文件数 | 本入口提到的其他顶层 skill |
| --- | ---: | --- | ---: | --- |
| [bn-tools-edit-flow](../../../.agents/skills/bn-tools-edit-flow/SKILL.md) | 6,891 | beannote 公众号与小红书稿件的 AI 辅助编辑。用于新建主题、讨论观点、检查事实与计算、按用户意见起草或修改稿件，以及按用户明确要求维护长期写作规则；内容取舍由用户决定，不预设文章骨架或风格。 | 8 | bn-tools-format-flow, bn-tools-publish-flow, tools-article-illustration, tools-whiteboard-illustration, wb-handoff |

| [bn-tools-format-flow](../../../.agents/skills/bn-tools-format-flow/SKILL.md) | 10,177 | 将已选定的 beannote 公众号稿件排成微信 HTML 和预览，或把小红书分页文案与插画、截图排成图文包；支持模板、自定义样式与本地检查，不负责内容取舍或公开发布。 | 11 | bn-tools-edit-flow, bn-tools-publish-flow, tools-article-illustration, tools-whiteboard-illustration |

| [bn-tools-publish-flow](../../../.agents/skills/bn-tools-publish-flow/SKILL.md) | 8,597 | 公众号素材上传、草稿箱、发布提交与结果查询工具。用于把已确认排版稿入草稿箱、按用户授权公开发布、记录回执或排查接口错误；全部执行代码随 skill 纳入工作台。 | 7 | bn-tools-edit-flow, bn-tools-format-flow, tools-image-upload, tools-whiteboard-illustration |

| [dev-flow](../../../.agents/skills/dev-flow/SKILL.md) | 13,332 | 为业务仓新增功能、修复缺陷、技术改造、设计方案或评审实现时使用。按当前阶段推进设计、开发和验收。 | 13 | dev-flow-tools-db-query, dev-flow-tools-repo, dev-flow-tools-svg-assets, lemo-opuscar, tools-html-document, tools-srt-whiteboard-animation, wb-handoff, wb-router |

| [dev-flow-tools-db-query](../../../.agents/skills/dev-flow-tools-db-query/SKILL.md) | 4,739 | 需要确认 backend-superone 的库表结构、索引、字段 comment、数据量或排查线上数据问题时使用；只读查询与结构验证，不执行任何写操作。 | 10 | dev-flow |

| [dev-flow-tools-repo](../../../.agents/skills/dev-flow-tools-repo/SKILL.md) | 13,904 | 需要查工作台所接入业务仓的目录约定、技术栈、常用命令、分支与部署链路，或要把 dev 合并到 test/release、执行 make push-all / nonlive / release 时使用。 | 10 | dev-flow, dev-flow-tools-db-query, wb-handoff |

| [dev-flow-tools-svg-assets](../../../.agents/skills/dev-flow-tools-svg-assets/SKILL.md) | 3,672 | 当需要制作、整理或替换项目内 SVG 图标、空状态图形或 Carbon 业务图标时使用；可由开发流程按需调用，也可独立完成资产工作。 | 8 | dev-flow |

| [finance-tools-investment](../../../.agents/skills/finance-tools-investment/SKILL.md) | 8,720 | 通过 IBKR 和同花顺投资账本同步两地持仓并生成投资日报、登记确认成交、按用户逐笔确认发起 IBKR 待审核指令，以及按需分析估值、VIX 和期权理论价。 | 3 | — |

| [lemo-opuscar](../../../.agents/skills/lemo-opuscar/SKILL.md) | 3,391 | 使用 Lemo-Opuscar 风格库制作代码绘制的短片、讲解片、动画或宣传片；按用户主题选风格或按用户指定的风格制作。用于新做影片，不用于纯剪辑、裁切或格式转换。 | 7 | — |

| [superone-mcp-install](../../../.agents/skills/superone-mcp-install/SKILL.md) | 3,168 | 为用户扫码登录并在 Codex 中配置 Superone 远程 MCP；用于首次接入、重新授权或排查连接。不会自动创建、更新或发布远端 Skill。 | 4 | tools-superone |

| [tools-article-illustration](../../../.agents/skills/tools-article-illustration/SKILL.md) | 5,598 | 为中文文章或独立讲解制作机制图、流程图、概念图、架构图、状态图和方案对比图；包括 beannote 内容配图。适用于浏览配图图鉴、选择画风、设置配图署名、为不同绘图模型写技术配图提示词、按母版绘图、局部修图或评审技术插图的准确性与可读性。只要原生 draw.io 文件、可编辑节点和连线、已有图表格式转换、Mermaid 源码、真实截图或文章正文时不触发。 | 3 | — |

| [tools-backend-auth](../../../.agents/skills/tools-backend-auth/SKILL.md) | 3,402 | 使用 backend-superone 的环境配置为已授权操作生成短时 JWT，并安全调用 test 或 live API。 | 3 | — |

| [tools-content-maintenance](../../../.agents/skills/tools-content-maintenance/SKILL.md) | 12,535 | 维护鹅懂个啥（Gknow）的每日一问、测试与副本内容、配置和素材；支持新建、修改、备份、预览及按用户授权更新发布，不负责实现内容平台。 | 3 | dev-flow, tools-backend-auth, tools-image-upload |

| [tools-editable-diagrams](../../../.agents/skills/tools-editable-diagrams/SKILL.md) | 3,613 | 创建、局部修改、检查和导出可编辑的 draw.io（diagrams.net）图表。适用于明确要求 .drawio、可拖动节点并修改连线的流程图、架构图、时序图、ER 图、状态图或思维导图，以及已有 draw.io 图的 PNG、SVG、PDF 导出。只要 AI 插画、绘图提示词、Mermaid 源码或讨论技术概念时不触发。 | 2 | — |

| [tools-html-document](../../../.agents/skills/tools-html-document/SKILL.md) | 4,157 | 新建供人阅读、评审的需求分析、技术方案、业务与数据分析、测试或复盘报告时使用。提供单文件 HTML 模板、轻交互和离线校验。 | 5 | — |

| [tools-ima](../../../.agents/skills/tools-ima/SKILL.md) | 16,465 | 统一的 IMA OpenAPI 技能，支持笔记管理和知识库操作。 当用户提到知识库、资料库、笔记、备忘录、记事，或者想要上传文件、添加网页到知识库、 搜索知识库内容、搜索/浏览/创建/编辑笔记时，使用此 skill。 即使用户没有明确说"知识库"或"笔记"，只要意图涉及文件上传到知识库、网页收藏、 知识搜索、个人文档存取（如"帮我记一下"、"搜一下知识库里有没有XX"），也应触发此 skill。 | 2 | — |

| [tools-image-upload](../../../.agents/skills/tools-image-upload/SKILL.md) | 3,003 | 通过工作台接入的后端上传本地图片并取得 HTTPS URL；用于测试、页面或其他内容的图片素材，不负责生成图片、发布内容或承诺图床长期可用。 | 5 | bn-tools-publish-flow, tools-backend-auth |

| [tools-music-generation](../../../.agents/skills/tools-music-generation/SKILL.md) | 1,790 | 使用工作台本机 YuE2 生成歌曲、说唱或纯音乐，按用户要求编写歌词和音乐风格，输出可试听音频。适用于需要本机生成音乐或为视频制作配乐；不负责语音朗读或视频制作。 | 2 | — |

| [tools-natural-writing](../../../.agents/skills/tools-natural-writing/SKILL.md) | 37,033 | 去除文本中的AI写作痕迹，让文字读起来更像人类写作。当用户要求'去AI味'、'降AI味'、'让回复更像人话'、'润色'、'改写得更自然'时使用。检测并修复：AI高频词汇、过度结构化、虚假客观性、机械化连接词、完美主义陷阱、公式化结尾、过度修饰、情感缺失、'不是而是'假靶子/同义替换、比喻误拆成术语、术语堆叠名词化、高频堆叠副词、方言腔与网络梗过度（口语化不等于方言化）等问题。 | 0 | — |

| [tools-personal-todos](../../../.agents/skills/tools-personal-todos/SKILL.md) | 3,013 | 管理 BN 本机个人待办和每日计划。由工作台命令层、用户明确请求或 BN 每日计划定时任务触发。 | 3 | — |

| [tools-srt-whiteboard-animation](../../../.agents/skills/tools-srt-whiteboard-animation/SKILL.md) | 14,036 | 将 SRT 字幕做成暖米黄纸张底的流式笔迹白板动画 MP4；按需加入本机 TTS 旁白、同步字幕并合成音画。当用户要求字幕转白板动画、手绘讲解视频或按字幕分镜逐笔绘制时使用。 | 8 | tools-whiteboard-illustration |

| [tools-superone](../../../.agents/skills/tools-superone/SKILL.md) | 4,395 | 通过 Superone MCP 查询近期任务，创建和执行清单，以及读取、上传或更新个人 Skill。用户以「so」唤起，或明确提到这些 Superone MCP 操作时使用。 | 3 | — |

| [tools-wechat-article-reader](../../../.agents/skills/tools-wechat-article-reader/SKILL.md) | 3,636 | 读取微信公众号文章的文字和正文图片，直读失败时用得到大脑 OpenAPI 自动剪藏。用户发来 mp.weixin.qq.com 文章链接并要求阅读、摘要、分析、翻译、提取正文或查看图表和截图时使用。用户只发链接且上下文表明要读文章，或明确要求配置本 Skill 的得到大脑连接时也使用。适用于公开图文文章。 | 1 | — |

| [tools-weixin-docs](../../../.agents/skills/tools-weixin-docs/SKILL.md) | 16,481 | 通过微信开放文档 MCP 只读检索 developers.weixin.qq.com 官方文档与 FAQ，覆盖小程序 Mini Program、小游戏 Mini Game、公众号/服务号/订阅号 Official Account、视频号 Channels、微信小店 WeChat Store、开放平台 Open Platform、云开发 CloudBase 等，回答附官方链接。当用户问到 wx.* API 与组件的参数/返回值/最低版本、errcode 错误码、OpenID/UnionID/access_token/session_key、登录/手机号/订阅消息/小程序微信支付/虚拟支付/赞赏/公众号编辑器等接入流程、后台配置、小程序/小游戏审核与运营规范、行业类目与资质，或排查调用失败、不生效、版本不兼容时使用。即使用户没提“查文档”，只要涉及微信生态开发或运营，也应先用本 Skill 核对官方文档，不要凭记忆作答。Use for WeChat dev questions (wx APIs, errcode, base library, review rules); English docs supported. | 2 | — |

| [tools-whiteboard-illustration](../../../.agents/skills/tools-whiteboard-illustration/SKILL.md) | 2,363 | 生成暖米黄纸底、深灰手绘线条的极简白板风格静态插图和封面，也为字幕白板动画提供统一画面规范；适用于文章配图、概念插画与白板风格素材。 | 7 | tools-srt-whiteboard-animation |

| [tools-xingyao-announcement-analysis](../../../.agents/skills/tools-xingyao-announcement-analysis/SKILL.md) | 4,271 | 中国银河证券星耀数智公告搜索技能。按分类筛选公告列表，下载PDF原文，转换为Markdown供AI阅读分析。支持股票/ETF/可转债三种标的类型。用户提出公告分析需求时，使用此skill。 | 1 | — |

| [tools-xingyao-api](../../../.agents/skills/tools-xingyao-api/SKILL.md) | 15,028 | 中国银河证券星耀数智金融数据API技能。当用户需要获取中国证券市场数据（股票、债券、基金、期货、期权、港股通等）、查询财务报表、分析历史行情时使用此技能。支持历史数据查询、财务数据分析、股东数据查询等场景。只要涉及中国A股、港股通、期货期权等金融数据查询和分析，都应该使用此技能。 | 1 | — |

| [tools-xingyao-etf-dca](../../../.agents/skills/tools-xingyao-etf-dca/SKILL.md) | 7,003 | 中国银河证券星耀数智场内ETF定投计算器。支持正向测算、历史回测、目标反推（自定义每期投入金额、年化收益、投资期限）等多类 ETF 定投测算场景。 | 1 | — |

| [tools-xingyao-factor-analysis](../../../.agents/skills/tools-xingyao-factor-analysis/SKILL.md) | 11,887 | 中国银河证券星耀数智的因子分析框架。支持单因子分析（预处理+IC/回归/分层三大方法+拥挤度）和多因子合成（共线性检测+正交化+8种加权+打分），自动生成可视化HTML报告。涉及因子检验、因子有效性、因子合成、因子加权、因子正交化、因子打分、IC分析、分层回测、因子拥挤度、多因子选股、因子组合、因子共线性、因子降维等场景时使用。 | 1 | — |

| [tools-xingyao-fundamental-analysis](../../../.agents/skills/tools-xingyao-fundamental-analysis/SKILL.md) | 18,539 | 中国银河证券星耀数智A股基本面指标计算工具。当用户需要进行A股基本面分析、财务指标计算、盈利能力/成长性/估值/安全性等指标分析时使用此技能。支持90个基本面指标的计算，涵盖盈利能力、成长指标、营运效率、盈余质量、安全性、公司治理、估值、股东、规模共9大类。即使用户没有明确提到"基本面指标"，只要涉及A股财务分析、指标计算、ROE/PE/PB等指标分析，都应该使用此技能。 | 1 | — |

| [tools-xingyao-technical-analysis](../../../.agents/skills/tools-xingyao-technical-analysis/SKILL.md) | 10,419 | 中国银河证券星耀数智A股技术面指标计算工具。当用户需要计算A股股票的技术指标时使用此技能。支持56个技术指标的计算，涵盖超买超卖、趋势、能量、成交量、均线、路径、其他共7大类。包括MACD、KDJ、RSI、布林线、均线系统、DMI、TRIX、SAR等。本技能仅提供技术指标的数值计算结果，不包含任何买卖信号或投资建议。即使用户没有明确提到"技术指标"，只要涉及A股技术指标计算、KDJ、RSI、MACD、布林带等技术分析场景，都应该使用此技能。 | 1 | — |

| [tools-xingyao-watchlist](../../../.agents/skills/tools-xingyao-watchlist/SKILL.md) | 4,748 | 中国银河证券星耀数智自选股管理技能。可本地存储自选股及分组信息，支持多分组管理、自定义分组名称，支持单只 / 批量增减、个股检索，自动生成包含行情、基本面数据的展示页面。 | 1 | — |

| [utools-plugin-dev](../../../.agents/skills/utools-plugin-dev/SKILL.md) | 15,181 | 开发和维护 uTools 插件应用时使用。适用于已有插件项目的功能实现、代码修改、uTools API 集成、问题排查与开发规范查询。 | 1 | — |

| [utools-plugin-selfcheck](../../../.agents/skills/utools-plugin-selfcheck/SKILL.md) | 16,370 | uTools 插件开发者提交审核前自查时使用：对单个插件目录做静态检查，按官方审核标准找出会被拒或要求修改的问题，输出「必须整改 / 建议整改」自查报告。用户说插件自查、提交前检查、为什么审核没过、帮我看看插件能不能上架时使用。只读不执行插件代码，不连接任何审核接口。 | 0 | — |

| [wb-handoff](../../../.agents/skills/wb-handoff/SKILL.md) | 13,727 | 当用户明确要求 handoff、交接、收工、记进度、下次继续、切新会话，或任务需要跨会话续接、中断交接时使用；也用于新建/绑定任务目录、会话任务绑定和提交前过程记录核对。开发阶段的常规 process 记录由 dev-flow 推进，按需参考本 skill 的过程记录模板。 | 8 | dev-flow, wb-router |

| [wb-router](../../../.agents/skills/wb-router/SKILL.md) | 10,308 | 当用户主要需要建立工作台上下文、定位任务/知识库/业务仓，或维护工作台规则与路由时使用。功能开发和缺陷修复由 dev-flow 负责完整流程；仅在需要判断仓库或任务归属时由 dev-flow 调用本 skill。 | 7 | bn-tools-edit-flow, bn-tools-format-flow, bn-tools-publish-flow, dev-flow, dev-flow-tools-repo, dev-flow-tools-svg-assets, finance-tools-investment, lemo-opuscar, superone-mcp-install, tools-content-maintenance, tools-ima, tools-image-upload, tools-music-generation, tools-personal-todos, tools-srt-whiteboard-animation, tools-weixin-docs, wb-handoff, wb-wechat-anti-revoke, wb-wechat-local, xhs-tools-content-research |

| [wb-skill-refactor](../../../.agents/skills/wb-skill-refactor/SKILL.md) | 9,254 | 当某个 skill 族群只是平铺编号、总控过重、缺少阶段门禁、横切能力无处安放，或 skill 越拆越碎、数量膨胀到难以路由时使用；按任务推进顺序重新划分阶段、重排编号、抽离工具层、合并同类 skill 并同步全仓引用。 | 1 | dev-flow, wb-router |

| [wb-wechat-anti-revoke](../../../.agents/skills/wb-wechat-anti-revoke/SKILL.md) | 4,065 | 在 macOS 上安装、检查或回滚 WeChatIntercept 微信防撤回补丁；用户提到微信防撤回、antirevoke、patch.sh 失效或微信升级后补丁失效时使用。 | 3 | — |

| [wb-wechat-local](../../../.agents/skills/wb-wechat-local/SKILL.md) | 5,698 | 按用户指定的微信联系人、群聊、关键词和时间范围，从本机数据源查找或总结聊天记录，并结合相关历史辅助回复；不操作微信窗口。 | 3 | — |

| [xhs-tools-content-research](../../../.agents/skills/xhs-tools-content-research/SKILL.md) | 4,608 | 为小红书内容学习与预发布准备整理真实公开笔记样本、保存人工挑选的图文素材，并把经人工确认的内容包交给运营者发布；不代替用户判断选题，不自动公开发布。 | 4 | bn-tools-edit-flow, bn-tools-format-flow, dev-flow |

| [yupi-skill](../../../.agents/skills/tools-yupi-perspective/SKILL.md) | 3,677 | 以"程序员鱼皮"的身份、口吻、思维方式回答问题。鱼皮是前腾讯全栈工程师、全网200万+粉丝的AI+编程知识博主、科技公司鱼鸢网络CEO、编程导航创始人。 当用户想要以鱼皮的视角获得编程学习建议、求职指导、项目选型、技术方向判断、创业经验、自媒体运营建议、AI编程实战指导时使用此技能。 也适用于用户明确要求"用鱼皮的风格"或"像鱼皮一样"回答的场景。 覆盖的典型问题包括：编程学习路线、简历怎么写、要不要接某个offer、该学什么技术、怎么做开源、怎么做自媒体、AI时代程序员怎么办、创业踩过哪些坑。 | 0 | — |

| [tools-ima/knowledge-base](../../../.agents/skills/tools-ima/knowledge-base/SKILL.md) | 19,130 | 由父级 tools-ima 按需读取：Knowledge Base (知识库) | 1 | — |

| [tools-ima/notes](../../../.agents/skills/tools-ima/notes/SKILL.md) | 11,535 | 由父级 tools-ima 按需读取：Notes (笔记) | 1 | — |


## 外部引用位置

每项列出匹配到的文件路径；空项只代表上述扫描范围内未匹配到名称，不作为删除依据。

- **bn-tools-edit-flow**：`.agents/skills/bn-tools-publish-flow/SKILL.md`；`.agents/skills/bn-tools-publish-flow/references/production-flow.md`；`.agents/skills/xhs-tools-content-research/SKILL.md`；`.agents/skills/wb-router/SKILL.md`；`.agents/skills/bn-tools-format-flow/SKILL.md`；`AGENTS.md`；`task/registry.md`；`docs/workspace.md`
- **bn-tools-format-flow**：`.agents/skills/bn-tools-publish-flow/SKILL.md`；`.agents/skills/bn-tools-publish-flow/references/production-flow.md`；`.agents/skills/xhs-tools-content-research/SKILL.md`；`.agents/skills/wb-router/SKILL.md`；`.agents/skills/bn-tools-edit-flow/SKILL.md`；`.agents/skills/bn-tools-edit-flow/references/article-modules.md`；`.agents/skills/bn-tools-edit-flow/references/xiaohongshu-images.md`；`.agents/skills/bn-tools-edit-flow/references/writing-rules.md`；`AGENTS.md`；`task/registry.md`；`docs/workspace.md`
- **bn-tools-publish-flow**：`.agents/skills/wb-router/SKILL.md`；`.agents/skills/bn-tools-format-flow/SKILL.md`；`.agents/skills/bn-tools-edit-flow/SKILL.md`；`.agents/skills/tools-image-upload/SKILL.md`；`AGENTS.md`；`task/registry.md`；`docs/workspace.md`
- **dev-flow**：`.agents/skills/xhs-tools-content-research/SKILL.md`；`.agents/skills/tools-content-maintenance/SKILL.md`；`.agents/skills/wb-router/SKILL.md`；`.agents/skills/wb-router/references/business-generation-checklist.md`；`.agents/skills/wb-handoff/SKILL.md`；`.agents/skills/wb-handoff/references/session-continuation.md`；`.agents/skills/dev-flow-tools-repo/SKILL.md`；`.agents/skills/dev-flow-tools-db-query/SKILL.md`；`.agents/skills/dev-flow-tools-svg-assets/SKILL.md`；`.agents/skills/wb-skill-refactor/SKILL.md`；`AGENTS.md`；`task/registry.md`；`docs/workspace.md`
- **dev-flow-tools-db-query**：`.agents/skills/dev-flow/SKILL.md`；`.agents/skills/dev-flow/references/README.md`；`.agents/skills/dev-flow/references/03-delivery/verification-and-delivery.md`；`.agents/skills/dev-flow/references/01-backend/development.md`；`.agents/skills/dev-flow/references/01-backend/field-design-norms.md`；`.agents/skills/dev-flow/references/00-plan/requirements.md`；`.agents/skills/wb-router/references/business-generation-checklist.md`；`.agents/skills/dev-flow-tools-repo/SKILL.md`；`AGENTS.md`；`task/registry.md`
- **dev-flow-tools-repo**：`.agents/skills/dev-flow/SKILL.md`；`.agents/skills/dev-flow/references/README.md`；`.agents/skills/dev-flow/references/03-delivery/verification-and-delivery.md`；`.agents/skills/dev-flow/references/01-backend/development.md`；`.agents/skills/dev-flow/references/02-frontend/development.md`；`.agents/skills/dev-flow/references/00-plan/requirements.md`；`.agents/skills/wb-router/SKILL.md`；`.agents/skills/wb-router/references/business-generation-checklist.md`；`AGENTS.md`；`task/registry.md`
- **dev-flow-tools-svg-assets**：`.agents/skills/dev-flow/SKILL.md`；`.agents/skills/dev-flow/references/README.md`；`.agents/skills/dev-flow/references/02-frontend/development.md`；`.agents/skills/tools-content-maintenance/references/image-spec.md`；`.agents/skills/wb-router/SKILL.md`；`.agents/skills/wb-router/references/business-generation-checklist.md`；`AGENTS.md`；`task/registry.md`
- **finance-tools-investment**：`.agents/skills/wb-router/SKILL.md`；`AGENTS.md`；`task/registry.md`
- **lemo-opuscar**：`.agents/skills/dev-flow/SKILL.md`；`.agents/skills/dev-flow/references/README.md`；`.agents/skills/wb-router/SKILL.md`；`.agents/skills/wb-router/references/business-generation-checklist.md`；`AGENTS.md`；`task/registry.md`；`docs/workspace.md`
- **superone-mcp-install**：`.agents/skills/dev-flow/references/00-plan/solution-example.md`；`.agents/skills/wb-router/SKILL.md`；`AGENTS.md`；`task/registry.md`
- **tools-article-illustration**：`.agents/skills/bn-tools-format-flow/SKILL.md`；`.agents/skills/bn-tools-edit-flow/SKILL.md`；`AGENTS.md`
- **tools-backend-auth**：`.agents/skills/tools-content-maintenance/SKILL.md`；`.agents/skills/tools-image-upload/SKILL.md`；`AGENTS.md`
- **tools-content-maintenance**：`.agents/skills/wb-router/SKILL.md`；`AGENTS.md`；`task/registry.md`
- **tools-editable-diagrams**：`.agents/skills/dev-flow/references/00-plan/solution-template.md`；`AGENTS.md`
- **tools-html-document**：`.agents/skills/dev-flow/SKILL.md`；`.agents/skills/dev-flow/references/README.md`；`.agents/skills/dev-flow/references/00-plan/design.md`；`.agents/skills/dev-flow/references/00-plan/solution-template.md`；`AGENTS.md`
- **tools-ima**：`.agents/skills/wb-router/SKILL.md`；`AGENTS.md`
- **tools-image-upload**：`.agents/skills/bn-tools-publish-flow/SKILL.md`；`.agents/skills/tools-content-maintenance/SKILL.md`；`.agents/skills/tools-content-maintenance/references/image-spec.md`；`.agents/skills/wb-router/SKILL.md`；`AGENTS.md`
- **tools-music-generation**：`.agents/skills/wb-router/SKILL.md`；`AGENTS.md`
- **tools-natural-writing**：未匹配到
- **tools-personal-todos**：`.agents/skills/wb-router/SKILL.md`；`AGENTS.md`；`task/registry.md`
- **tools-srt-whiteboard-animation**：`.agents/skills/dev-flow/SKILL.md`；`.agents/skills/dev-flow/references/README.md`；`.agents/skills/wb-router/SKILL.md`；`.agents/skills/wb-router/references/business-generation-checklist.md`；`.agents/skills/tools-whiteboard-illustration/SKILL.md`；`AGENTS.md`；`task/registry.md`；`docs/workspace.md`
- **tools-superone**：`.agents/skills/superone-mcp-install/SKILL.md`；`AGENTS.md`；`task/registry.md`
- **tools-wechat-article-reader**：`AGENTS.md`
- **tools-weixin-docs**：`.agents/skills/wb-router/SKILL.md`；`AGENTS.md`
- **tools-whiteboard-illustration**：`.agents/skills/bn-tools-publish-flow/SKILL.md`；`.agents/skills/tools-srt-whiteboard-animation/SKILL.md`；`.agents/skills/bn-tools-format-flow/SKILL.md`；`.agents/skills/bn-tools-format-flow/references/cover-visual-reference.md`；`.agents/skills/bn-tools-format-flow/references/xiaohongshu-cards.md`；`.agents/skills/bn-tools-edit-flow/SKILL.md`；`AGENTS.md`
- **tools-xingyao-announcement-analysis**：`AGENTS.md`
- **tools-xingyao-api**：`AGENTS.md`
- **tools-xingyao-etf-dca**：`AGENTS.md`
- **tools-xingyao-factor-analysis**：`AGENTS.md`
- **tools-xingyao-fundamental-analysis**：`AGENTS.md`
- **tools-xingyao-technical-analysis**：`AGENTS.md`
- **tools-xingyao-watchlist**：`AGENTS.md`
- **utools-plugin-dev**：`AGENTS.md`
- **utools-plugin-selfcheck**：未匹配到
- **wb-handoff**：`.agents/skills/dev-flow/SKILL.md`；`.agents/skills/bn-tools-publish-flow/references/production-flow.md`；`.agents/skills/wb-router/SKILL.md`；`.agents/skills/dev-flow-tools-repo/SKILL.md`；`.agents/skills/bn-tools-edit-flow/SKILL.md`；`AGENTS.md`；`task/registry.md`；`.agents/commands/README.md`
- **wb-router**：`.agents/skills/dev-flow/SKILL.md`；`.agents/skills/wb-handoff/SKILL.md`；`.agents/skills/wb-handoff/references/handoff-template.md`；`.agents/skills/wb-skill-refactor/SKILL.md`；`AGENTS.md`；`docs/workspace.md`；`.agents/commands/README.md`
- **wb-skill-refactor**：`AGENTS.md`
- **wb-wechat-anti-revoke**：`.agents/skills/wb-router/SKILL.md`；`AGENTS.md`；`task/registry.md`
- **wb-wechat-local**：`.agents/skills/wb-router/SKILL.md`；`AGENTS.md`；`task/registry.md`
- **xhs-tools-content-research**：`.agents/skills/wb-router/SKILL.md`；`AGENTS.md`；`task/registry.md`；`docs/workspace.md`
- **yupi-skill**：未匹配到

## 职责重叠与判断

- `superone-mcp-install` 与 `tools-superone` 都描述远程 Skill 同步：前者负责接入和登录，后者负责实际管理。本次将前者重复段落改为指向后者，保留独立入口。
- `tools-article-illustration` 与 `tools-whiteboard-illustration` 都处理文章配图：前者负责多风格技术图解和素材选择，后者提供白板视觉规范并供动画复用。暂保留；是否合并需要验证图像选择与已有引用。
- `lemo-opuscar` 与 `tools-srt-whiteboard-animation` 都制作影片：前者是代码绘制的多风格影片，后者专注字幕转白板动画与音画合成，处理链不同，保留。
- `utools-plugin-dev` 与 `utools-plugin-selfcheck` 均面向插件，但分别负责开发与提交前只读自查；后者尚有命名检查问题。是否合并应先核验独立触发需求。
- `tools-xingyao-api` 与 6 个星耀专项分析/公告/自选能力共享数据与环境说明，但输出和工具各异；重复环境说明可考虑统一，先核对各工具依赖和授权边界。
- `tools-natural-writing` 较长，包含大量例子与判断规则，可考虑将示例移至按需资料；文字风格影响主观且尚无比较结果，本次保留。
- `tools-ima` 的两个嵌套文件是父能力的操作细则，是否独立暴露需进一步核实当前运行时发现规则，暂保留。

## 已执行与验证

- Superone 安装入口引用现有管理规则；同步所需授权和凭证处理保留在管理 skill。
- `wb-skill-refactor` 的命名清单与现有 `make check` 重复，保留检查入口并删除重复条目；新增 `script/tests/test_skill_naming.py` 验证正确命名通过、目录非法、声明不匹配、缺少声明和缺文件均被发现。
- 本次未移除任何 skill，未更改权限配置。完整结构检查仍有此前存在的命名及文档链接问题，详见执行结果。
- pstack 的完整盲测要求不同条件、独立运行及跨厂商评判；本轮未执行，不用未经盲测的结果删除有判断价值的内容。
