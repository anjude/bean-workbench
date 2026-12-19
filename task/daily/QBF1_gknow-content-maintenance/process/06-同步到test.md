# 投资人行为测试同步到 test

- 日期：2026-11-22
- 测试 key：`investor-behavior`
- 来源：live `content_version=5`，未发布。
- 目标：test `content_version=1`，未发布。

先回读 test 详情，确认该 key 不存在，再以 `assessment_type=finance` 创建配置。同步标题、摘要、专属封面、展示顺序和完整 content；没有更改 live。

创建后通过 test 管理员详情接口回读核对，确认标题为“你像历史上哪个投资人？”，18 道题、20 个行为维度、18 个具体人物或机构结果，content 与本地 [`assessment.json`](../../../../business-repo/uni-chill-goose/docs/content/assessments/investor-behavior/content/assessment.json) 一致，顶层封面 URL 保留，`test_status=0`。回读快照与元数据见项目目录 [`assessment-test-v1.json`](../../../../business-repo/uni-chill-goose/docs/content/assessments/investor-behavior/content/assessment-test-v1.json) 和 [`assessment-test-v1-metadata.json`](../../../../business-repo/uni-chill-goose/docs/content/assessments/investor-behavior/content/assessment-test-v1-metadata.json)。未执行发布。
