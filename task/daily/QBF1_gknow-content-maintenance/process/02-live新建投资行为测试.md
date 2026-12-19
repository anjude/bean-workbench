# live 新建投资行为相似度测试

- 日期：2026-11-22
- 测试 key：`investor-behavior`
- 标题：你像哪种投资人？
- 内容目录：[投资行为测试](../../../../business-repo/uni-chill-goose/docs/content/assessments/investor-behavior/README.md)

## 配置内容

- 12 道单线投资情境题，选项按行为维度计分。
- 20 个行为维度，覆盖估值、长期持有、成长赛道、集中与分散、趋势和龙头、事件催化、ST 困境、杠杆、量化、宏观、摊平、止损、亏损加码、提前止盈、流动性风险、跟风和指数投资。
- 18 个结果对象，包括巴菲特、格雷厄姆、彼得·林奇、约翰·博格、索罗斯、林园、葛卫东、章建平、吴鸣霄（ST 案例）、九坤量化机构、LTCM、Leopold／Situational Awareness，以及 A 股龙头追击者、配资冲刺者、ST 重整潜伏者、亏损后加码交易者、纪律止损交易者、跟风追热点散户等综合行为原型。
- 评分策略为 `weighted`，每次只选最高分的一个结果；同分按配置顺序作确定性决胜。真实人物以公开资料中的行为线索作参考，综合原型不对应具体个人。
- 首次创建时误复用财务自由测试封面；用户指出后补做专属封面与分享图。图片记录及来源见项目内容目录 README。

## live 写入与回读

- 用户明确授权直接写入 live 数据库。
- 写入前通过 live 列表确认当前有 4 个测试，`investor-behavior` 尚不存在；没有覆盖或更新其他测试。
- 调用管理员创建接口成功，返回 `content_version=1`。
- 创建后调用 live 详情接口回读，业务码为 0；核对 `content_version=1`、`test_status=0`、12 题、18 个结果、20 个维度，以及选项分值和结果权重只引用已声明维度。
- 后按用户反馈生成专属封面和分享图，分别上传 live 图床；HTTP 读取均成功。使用 `content_version=1` 更新 `cover_url` 与配置中的 `share_image_url`，接口返回版本 2。
- 版本 2 详情回读确认封面和分享图 URL、题目与结果数量、`test_status=0`；当前未发布，尚未在小程序页面做人工预览。
- 远端精确快照分别见项目内容目录 `content/assessment-live-v1.json` 和 `content/assessment-live-v2.json`；本地编辑源为 `content/assessment.json`。临时 OpenID 与请求文件仅用于本次操作，未写入仓库记录。

## 来源

各真实人物、机构与案例的参考链接及使用边界记录在项目内容目录的 `README.md`。Reuters 对 Leopold 的报道与证监会处罚材料分别支持其基金回撤案例和杠杆操纵风险背景；综合角色明确不映射单一真实个人。
