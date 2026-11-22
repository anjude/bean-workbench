# QBF1 鹅懂个啥内容维护

## 目标

持续维护「鹅懂个啥」小程序中的测试、副本内容与相关素材，并确保本地备份、目标环境配置和实际预览状态可追溯。

## 范围

- 业务仓：[uni-gknow](../../../business-repo/uni-gknow/README.md)；产品资料见[产品文档](../../../business-repo/uni-gknow/docs/README.md)。
- 测试、副本内容及图片素材维护使用 `tools-content-maintenance`；本地可恢复副本见[内容备份](../../../business-repo/uni-gknow/docs/content/README.md)。
- 内容标题、题目、叙事、选项和结果由用户决定；本任务按用户要求执行，不自行选题或替用户定稿。
- 业务规则、模板或小程序功能变化转入 `task/daily/QB81_gknow/` 或对应专项开发任务。

## 当前状态与待办

- 持续维护中。
- 已按用户要求新建投资行为相似度测试 `investor-behavior`：标题为“你像历史上哪个投资人？”，配置 18 道题、20 个行为维度、18 个具体人物或机构结果；live 版本 5 未发布，test 版本 1 未发布。行为维度用于判断相似度，最终只匹配一个具体人物或机构。已补专属封面与分享图、重整题目区分度、收窄约翰·博格权重并替换泛化结果。配置、图片、覆盖表和双环境回读快照见 [`投资行为测试内容`](../../../business-repo/uni-gknow/docs/content/assessments/investor-behavior/README.md)，操作记录见 [`live 新建记录`](process/02-live新建投资行为测试.md)、[`题目去重记录`](process/03-题目去重与live更新.md)、[`博格权重调整`](process/04-博格结果权重调整.md)、[`具体人物/机构结果调整`](process/05-具体人物机构结果调整.md)和[`同步到 test`](process/06-同步到test.md)。
- 后续待办：在小程序管理员预览中核对题目体验、结果分布与人物画像；用户确认后再决定是否发布。

## 专项任务

- 暂无
