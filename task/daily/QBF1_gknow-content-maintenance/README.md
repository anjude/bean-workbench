# QBF1 鹅懂个啥内容维护

## 目标

持续维护「鹅懂个啥」小程序中的测试、副本内容与相关素材，并确保本地备份、目标环境配置和实际预览状态可追溯。

## 范围

- 业务仓：[uni-chill-goose](../../../business-repo/uni-chill-goose/README.md)；产品资料见[产品文档](../../../business-repo/uni-chill-goose/docs/README.md)。
- 每日一问、测试、副本内容及图片素材维护使用 `tools-content-maintenance`；本地可恢复副本见[内容备份](../../../business-repo/uni-chill-goose/docs/content/README.md)。
- 内容标题、题目、叙事、选项和结果由用户决定；本任务按用户要求执行，不自行选题或替用户定稿。
- 业务规则、模板或小程序功能变化转入 `task/daily/QB81_gknow/` 或对应专项开发任务。

## 当前状态与待办

- 2026-12-17 已按人生课题重构社会化、职场、生活取舍及投资整合测试，test/live 均已回读；投资人匹配、鹅 BTI 在 live 下架，旧理财人格在两环境下架。小程序本地代码已调整为普通用户隐藏未发布项目，尚未上传；社会化 test/live 更新至 v4 并移除兜底选项。详见 [过程记录](process/18-人生课题测试重构.md)。


- 转盘简介入口和弹层已按[交互预览](plans/转盘简介-交互预览.html)实现；[五个转盘简介](plans/转盘简介-内容.md)已同步 test 和 live 并回读，前端已构建。小程序版本和真机体验待后续发布验收，见[过程记录](process/18-转盘简介.md)。

- 2026-12-17「社会化」与「职场潜规则」更正为两个测一测内容，两套此前各 20 题、4 个结果在 test 与 live 发布为版本 2（现已重构为版本 3）；配置与回读见 [社会化](../../../business-repo/uni-chill-goose/docs/content/assessments/social-change/README.md)、[职场潜规则](../../../business-repo/uni-chill-goose/docs/content/assessments/workplace-rules/README.md)，题稿见[这里](plans/社会化与职场潜规则-测一测题稿.md)。前端计分模拟与双环境普通用户回读通过，微信真机待验。此前[转盘草稿](plans/社会化与职场潜规则-转盘内容草稿.md)仅作选题素材。

- 2026-12-17「今天看哪部电影」转盘已发布至 test 和 live，更名后均为版本 3、250 部；[资料及场景标签](plans/今天看什么-电影资料与场景草稿.md)、[配置备份](../../../business-repo/uni-chill-goose/docs/content/wheels/movie/config.json)及[发布记录](process/17-电影转盘发布.md)。普通用户接口逐项回读一致，微信小程序实际体验待验。

- [每日一问首批六题](process/15-每日一问首批初始化.md)已在 test 和 live 启用。后续题库维护使用 tools-content-maintenance。

- 2026-12-12 [在职者职业探索题稿](plans/在职转行-职业探索题稿.md) 面向希望了解职业方向的在职者，涵盖岗位内发展、换岗与转行。39 题试答稿含计分、路径比较和试做案例，六类兴趣各 5 题。待试答，未上线。

- 2026-12-12「送什么礼物」由 50 项扩至 186 项，test 和 live 均已发布版本 2。见 [礼物清单](plans/送什么礼物.md)、[配置](plans/送什么礼物.json)、[礼盒图标](plans/送什么礼物.png) 和 [发布记录](process/14-送什么礼物.md)。

- 持续维护中。
- 「周末去哪逛」新增 28 个图书馆、展馆、商场和公园，test 共 88 项、版本 67；见 [扩充地点清单](plans/周末去哪逛-扩充地点清单.md) 与 [过程记录](process/12-周末去哪逛扩充地点.md)。
- 「周末玩点啥」已同步 test 和 live：90 项活动、五个筛选维度，均为已发布版本 6；见 [内容与标签](plans/周末玩点啥-内容与标签草案.md)、[配置](plans/周末玩点啥-内容配置草案.json) 和 [同步记录](process/12-周末玩点啥内容与标签同步.md)。
- 「周末去哪逛」白领场景筛选：test 已扩充至 88 项、版本 67、已发布，live 为版本 64；保留国家、省份、城市、区县，增加四个出行维度。逐项见 [标签清单](plans/周末去哪逛-白领场景逐项草案.md)，过程见 [同步记录](process/11-周末去哪逛白领场景标签.md)。
- 「今天吃什么」已按正餐、小吃和饮品重整本地候选及标签：68 项、7 个筛选维度；内容见 [逐项清单](plans/今天吃什么-内容与标签调整.md)，原版见 [版本 2 备份](plans/今天吃什么-修改前版本2.json)。test 和 live 均已同步至版本 10，均为已发布。
- 「周末去哪逛」标签、推荐与地点覆盖的本地调整草案见 [逐项对照](plans/周末去哪逛-数据调整草案.md) 和 [配置草案](plans/周末去哪逛-数据调整草案.json)；共 60 个地点，已同步 test 和 live，两个环境均为已发布版本 64。
- 已按用户授权更新「周末去哪逛」转盘的 56 条深圳景点备注：本地备份见 [`first-batch.json`](../../dev-flow/QB91_gknow-wheel-config/seed/first-batch.json)，test 回读 56/56 一致，版本 63，仍为已发布；逐项核验记录见 [大转盘备注更新](process/07-大转盘备注更新.md)。live 未写入、未发布。
- 已把同一批 56 条备注同步到 live：管理员固定为 `user_tab.id=1 AND admin=1`，OpenID 保存在忽略目录；live 版本从 7 升至 63，56/56 回读一致且仍已发布。验收与鉴权参数见 [live 备注同步](process/08-live备注同步.md)；未重新发布。
- 已按用户要求新建投资行为相似度测试 `investor-behavior`：标题为“你像历史上哪个投资人？”，配置 18 道题、20 个行为维度、18 个具体人物或机构结果；live 版本 5 未发布，test 版本 1 未发布。行为维度用于判断相似度，最终只匹配一个具体人物或机构。已补专属封面与分享图、重整题目区分度、收窄约翰·博格权重并替换泛化结果。配置、图片、覆盖表和双环境回读快照见 [`投资行为测试内容`](../../../business-repo/uni-chill-goose/docs/content/assessments/investor-behavior/README.md)，操作记录见 [`live 新建记录`](process/02-live新建投资行为测试.md)、[`题目去重记录`](process/03-题目去重与live更新.md)、[`博格权重调整`](process/04-博格结果权重调整.md)、[`具体人物/机构结果调整`](process/05-具体人物机构结果调整.md)和[`同步到 test`](process/06-同步到test.md)。
- 后续待办：在小程序管理员预览中核对题目体验、结果分布与人物画像；用户确认后再决定是否发布。

## 专项任务

- 暂无

- 2026-12-13「探索适合你的职业方向」已创建 test 未发布预览，30 道题、6 个兴趣方向，见 [配置与预览说明](../../../business-repo/uni-chill-goose/docs/content/assessments/career-interests/README.md)。

- 2026-12-13 [每日一问扩题 50 道试读](plans/每日一问-扩题50道试读.md) 覆盖 11 个主题，[本地配置](../../../business-repo/uni-chill-goose/docs/content/daily-question/20261213-pilot50.json) 已通过 prepare 和 preview，待审阅，未入库。

- 2026-12-13 [每日一问扩题 100 道试读](plans/每日一问-扩题100道试读.md) 保留前 50 道，新增[第 51 至 100 题配置](../../../business-repo/uni-chill-goose/docs/content/daily-question/20261213-pilot51-100.json)。两批预览通过，含原有 6 题共 106 个题键、标题和排序均无重复，待审阅，未入库。

- 2026-12-13 [每日一问扩题 100 道](plans/每日一问-扩题100道试读.md) 已入 live 草稿，逐题回读标题、分类、排序和完整内容（含 extra）一致，均为状态 1、版本 1。列表共 106 道，原有 6 道仍启用，版本 2，未改动。

- 2026-12-13 已按用户要求启用 live 新增 100 题，逐题回读状态 2、版本 2，完整内容一致。共 106 题全部启用，原 6 题未改动。

- 2026-12-13 test 已同步并启用同批 100 题，逐题回读状态 2、版本 2，完整内容含 extra 与本地配置一致。原 6 题未改动，列表共 106 题全部启用。
