# 开发任务列表（dev-flow）

本目录汇总当前走 dev-flow 流水线（`dev-flow-0000-plan-flow` → `0101/0102/0103/0104` 后端 → `0201~0205` 前端 → `0301` 验证）的开发任务。

完整任务登记与热/冷任务索引在 `task/registry.md`，本表只收「开发类、进行中」的任务，便于快速路由到最近上下文。

## 进行中

| 任务 | 目录 | 资源范围 | 状态 |
| --- | --- | --- | --- |
| 工作台管理界面 | `task/dev-flow/QBL2_workbench-admin-ui/` | 工作台级可扩展图形界面；包括自媒体生产、关注人物公开动态与持仓披露跟踪 | 自媒体模块进行中；关注动态方案待确认 |
| 鹅游戏方向重选 | `task/dev-flow/QBE1_gknow-game-direction/` | 「疯狂大鹅」方向评估与新玩法需求；旧人生模拟任务保留历史 | 进行中：新方向与首发范围待沟通 |
| 鹅的默契大作战优化 | `task/dev-flow/QBJ1_gknow-matching-game/` | `business-repo/uni-chill-goose`「鹅懂个啥」小程序；日常上下文见 `task/daily/QB81_gknow/` | 通过规则与热选项已实现并构建通过，待微信双客户端验收 |

## 约定

- 新开发需求走 `dev-flow`，设计方案放在任务目录 `plans/` 下的独立文档，任务 README 建立索引。
- 确认后再按端派发后端（`dev-flow-0101` 起）或前端（`dev-flow-0201` 起），收口走 `dev-flow-0301-verify-flow`。
- 本目录不放方案文档本身，只做索引；方案与过程记录写在各 `task/dev-flow/{任务编号}_{主题}/` 下。
