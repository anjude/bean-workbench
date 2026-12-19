# 业务仓知识库

这里按业务仓沉淀系统理解、上下文入口、常见约束和复用经验。

## 业务仓索引

- `backend-superone`：后端业务仓，位置为 `business-repo/backend-superone`。
- `uni-gnotes`：uni-app 前端业务仓，位置为 `business-repo/uni-gnotes`。
- `uni-carbon-space`：carbon 品牌 uni-app 前端业务仓，位置为 `business-repo/uni-carbon-space`。
- `uni-chill-goose`：鹅懂个啥趣味测试与小游戏小程序，位置为 `business-repo/uni-chill-goose`。
  - [产品功能地图与组织建议](uni-chill-goose-产品功能地图.md)：当前模块、功能组织判断、维护方向与候选扩展。
- `crazy-goose`：疯狂大鹅独立小游戏客户端，使用 Cocos Creator，首发微信小游戏，位置为 `business-repo/crazy-goose`，服务端用 `backend-superone`；任务入口为 `task/dev-flow/QB12_gknow-minigame/`。
- `frontend-contracts`：前后端协议仓，位置为 `business-repo/frontend-contracts`。
- `frontend-superone`：Nuxt / Web 前端业务仓，位置为 `business-repo/frontend-superone`。
- `frontend-investment-platform`：投资相关 Web 前端业务仓，位置为 `business-repo/frontend-investment-platform`。
- `utools-gnotes`：大鹅便签桌面工具仓，位置为 `business-repo/utools-gnotes`。
- `utools-bean-option`：uTools option 工具仓，位置为 `business-repo/utools-bean-option`。
- `beannote`：豆小匠 Note 内容管理库，面向理财自媒体的选题、生产、知识沉淀、素材、发布和复盘流程，位置为 `task/beannote`（内容库，已从 `business-repo/` 迁出到 `task/` 一级）。
- `hr`：工作台命令行工具（cobra），原 `bt` 子模块已上移并移除，位置为工作台根目录 `main.go` + `cmd/`，命令 `hr <subcommand>`；例如 `hr collect bilibili BVxxx` 调用工作台来源采集器。

## 默认分支约定

- `backend-superone` 默认分支为 `dev`。
- `uni-gnotes` 默认分支为 `release`。
- `uni-carbon-space` 默认分支为 `master`。
- `uni-chill-goose` 开发与生产统一使用 `release` 分支。
- `frontend-contracts` 默认分支为 `master`。
- `frontend-superone` 默认分支为 `master`。
- `frontend-investment-platform` 默认跟踪分支为 `release`。
- `utools-gnotes` 默认分支为 `release`。
- `utools-bean-option` 子模块跟踪 `release` 分支。
- `beannote` 默认分支为 `master`。

## Superone 编排关系

- 工作台是 Superone 多仓协作的全局入口，负责判断需求应该落到后端、前端、协议仓，还是只沉淀到知识库或 skill。
- `backend-superone` 负责服务端实现、数据模型、领域规则、接口和验证。
- `uni-gnotes` 负责跨端前端页面、状态、交互和接口消费。
- `uni-carbon-space` 负责 carbon 品牌下的跨端前端页面、状态、交互和接口消费。
- `uni-chill-goose` 负责鹅懂个啥小程序；长期产品定位见 `business-repo/uni-chill-goose/docs/README.md`；日常入口见 `task/daily/QB81_gknow/README.md`。
- `frontend-contracts` 负责 OpenAPI、前端类型、枚举和 API 契约文件。
- `frontend-superone`、`frontend-investment-platform` 和 `utools-*` 负责各自端侧实现。
- 涉及接口、DTO、枚举、错误码和字段语义变化时，由工作台编排后端实现与协议仓同步。
- 已迁入工作台的业务仓不再通过 `backend-superone/submodule/*` 访问；旧 submodule 路径不保留兼容入口。

## 路由提示

- 提到「躺平大鹅」「鹅懂个啥」「uni-chill-goose」「gknow」：优先路由到 `business-repo/uni-chill-goose`，产品决策读 `business-repo/uni-chill-goose/docs/README.md`，日常事项读 `task/daily/QB81_gknow/README.md`。
- 提到 `frontend-contracts`、`OpenAPI`、`契约`、`DTO 同步`：优先路由到 `business-repo/frontend-contracts`。
- 提到 `beannote`、`豆小匠 Note`、`理财自媒体`、`内容创作`、`选题池`、`文章复盘`：优先路由到 `task/beannote`，再读取该仓自己的内容工作流和 skill。
- 进入任一业务仓后，优先读取该仓根目录 `AGENTS.md`。

## 写入边界

这里只记录知识索引和稳定结论，不复制业务仓大段源码或文档。

通用源信息获取已归工作台 `tools/source-collector/`，标准资料包进入 `source/collected/`；beannote 通过 `script/import-source.py` 将资料复制到主题，采集器不再依赖内容仓。
