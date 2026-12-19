# 投资行为测试题目去重与 live 更新

- 日期：2026-11-22
- 测试 key：`investor-behavior`
- 更新前：live `content_version=2`、`test_status=0`，12 道题、20 个行为维度、18 个结果。
- 更新后：live `content_version=3`、`test_status=0`，18 道题、20 个行为维度、18 个结果。
- 本地内容与快照：项目 [`assessment.json`](../../../../business-repo/uni-chill-goose/docs/content/assessments/investor-behavior/content/assessment.json)、[`assessment-live-v3.json`](../../../../business-repo/uni-chill-goose/docs/content/assessments/investor-behavior/content/assessment-live-v3.json)。
- 覆盖与去重说明：项目 [`coverage-matrix-v3.md`](../../../../business-repo/uni-chill-goose/docs/content/assessments/investor-behavior/content/coverage-matrix-v3.md)。

## 修改依据

用户指出 12 题没有充分压缩依据，且行为区分度不足、存在重复。原 20 题只是候选场景池，12 题首版没有先建立覆盖表，属于主观挑选的草稿。本次据此重新分配题目：

- 18 道题覆盖 20 个行为维度；每个维度至少在两个不同题目中出现。
- 价格动量与社交跟随拆开；Q01 测价格先动时的信息判断，Q09 测强势龙头的参与方式，Q16 测朋友截图与群体消息推动。
- 下跌摊平与亏损后翻本拆开；Q04 测持仓回撤时的处理，Q05 测连续亏损后的下一笔交易，Q18 测账户整体亏损后的回本冲动。
- 价值折价、成长赛道和 ST 重整分别由 Q02、Q03、Q07 聚焦；杠杆意愿与资金期限错配分别由 Q06、Q15 聚焦。
- 早卖获利由 Q13 长期持仓盈利情境与 Q17 盘中短线回吐情境交叉观察，避免同一场景改写重复出题。
- 将宽泛、容易使安全倾向结果泛化的选项分值收窄到少数相关行为，减少单个“止损”“分散”等通用标签覆盖大量选项。

## 更新与核对

- 更新前读取 live 详情，确认版本 2、未发布状态；没有覆盖其他测试。
- 使用 `content_version=2` 更新配置，管理员接口返回版本 3。
- 再读取 live 详情，业务码为 0；确认 key、版本、未发布状态、18 题、20 维度、18 个结果，并逐项确认选项分值和结果权重只引用已声明维度。本地配置与 live 回读完全一致。
- 创建仍为 `test_status=0`，未公开发布；尚未在小程序中进行人工答题预览。用户此前只授权写入 live，并未要求发布。
- 题目覆盖表是内容设计记录，不是实测信度或区分度数据；真实答题数据尚未收集。
