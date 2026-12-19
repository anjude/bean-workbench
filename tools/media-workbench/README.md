# 工作台管理界面

工作台级图形界面项目。首个模块为自媒体工作台，包含主题稿件编辑、公众号排版预览/草稿箱和小红书 3:4 图文卡片导出。后续管理能力按独立需求设计接入。

## 启动

在工作台仓库根目录运行：

```sh
python3 tools/media-workbench/media_workbench/server.py
```

默认在浏览器打开 `http://127.0.0.1:8766`，按 `Ctrl+C` 停止。可用 `--port 端口号` 更换端口，`--no-browser` 仅启动服务不自动打开浏览器。服务只绑定回环地址，不向局域网提供访问；变更接口校验本机 Host/Origin。

需要 Python 3.9+、Go 和 backend-superone 本机配置；应用本身仅使用 Python 标准库。公众号排版复用 `.agents/skills/bn-tools-format-flow/`。草稿提交通过 `.agents/skills/tools-backend-auth/scripts/with_auth.go` 调用 Superone live API；正文图使用 `.agents/skills/tools-image-upload/` 的图片转 URL 接口，封面上传为公众号永久素材，再由后端创建草稿。凭证从本机 `.agents/local-config/image-upload/admin.jwt` 读取，不进入浏览器或日志。

## 内容与产物

- 直接读写 `task/beannote/topics/`，不创建独立内容库。
- 公众号读取 `发布稿_公众号.md`，兼容现有单稿 `发布稿.md`；小红书读取 `发布稿_小红书.md`。
- 新主题会创建 README 和两个平台 Markdown 文件。
- formatter HTML 与本地预览写入主题 `publish/media-workbench/`；封面副本与草稿回执写入主题 `publish/`。
- 公众号排版保留工作台原有六套模板，并新增「质感风」「杂志风」两套；默认仍是微信绿，可在预览时逐篇切换，草稿使用当次选择。
- 小红书图文卡片输出到主题 `publish/xhs-cards/`。
- 公众号草稿操作是显式按钮触发；主题内正文图片经 Superone 图片接口转换为微信 HTTPS URL，封面经后端上传为永久素材，草稿由 Superone 后端提交。应用没有公开发布操作；同主题已有 pending 或 accepted 回执会阻止重复创建。
- 小红书逐页工作区可按需调用本机图片模型；不提供小红书直发。

## 任务与方案

- 开发任务：[QBL2 工作台管理界面](../../task/dev-flow/QBL2_workbench-admin-ui/README.md)
- 首版方案：[工作台管理界面首版方案](../../task/dev-flow/QBL2_workbench-admin-ui/plans/工作台管理界面首版方案.md)
- 开源项目参考：[参考仓库索引](../../task/dev-flow/QBL2_workbench-admin-ui/plans/开源项目参考索引.md)


## 数据采集与复盘

- 页面右上角「数据复盘」提供公众号和小红书作品指标查询、按平台/主题筛选、作品与主题关联，以及发布后 1/3/7 日快照查看。缺失快照显示为暂无数据，不按 0 计算。
- 点击「同步数据」才会访问数据源。公众号复用本机发布工具的认证凭证，调用微信 `getarticletotaldetail`，需要已认证公众号和对应统计接口权限。
- 小红书点击「打开小红书登录」，在独立 Chrome 用户目录中手动登录创作者中心；同步只读取页面可见的已发布笔记和统计，不调用发布操作。需要 macOS Google Chrome 和 Node.js 22。
- 首次同步后，在工作台服务运行期间每天北京时间 08:15 自动同步；服务关闭期间不执行。启动工作台本身不会触发即时采集。
- 统计数据存放在忽略管理的 `.agents/local-config/media-workbench/metrics.sqlite`，目录权限 700、数据库权限 600。小红书登录态在同目录的独立 `chrome-profile/` 中；不要删除该目录，否则需要重新登录。
- 公众号可回补微信接口可提供的最近 30 个发表日；小红书每日保存一次累计指标快照，功能启用前的历史值无法还原。

## 小红书逐页图文 MVP

beannote 分页文案按 `## 第 N 页｜标题` 分段，加粗标题和正文会排入图片，`画面：` 作为制作说明。准备按页码索引的 JSON 素材配置：`image` 是相对 JSON 文件的本机截图或插画路径，`prompt` 是需要本机生成的插画描述，每页只能选其一；空对象为纯文字页。复用本机生成的插画时可在 `image` 同级加 `"illustration": true`，排版时裁掉插画周围空白；真实截图不设置此项。

```sh
.agents/local-config/models/xhs-image-venv/bin/python .agents/skills/bn-tools-format-flow/scripts/xhs_workflow.py \
  --pages /绝对路径/分页文案.md --assets /绝对路径/素材配置.json --output /绝对路径/新目录
```

生成器调用 `tools/local-image/generate.py`，使用 512 × 768、6 步、低内存预览；指定已有图片时保留比例。新目录包含逐页 PNG、预览 HTML、素材、分页文案和 ZIP；主题内的 `发布稿_小红书.md` 与 `置顶留言_小红书.md` 存在时复制进体验包。文案过长或素材缺失时停止并指出页码，不覆盖已有输出。生成失败后可把已生成的素材路径填入新配置，以新目录继续。

网页操作：选择主题，切换「小红书」，点击「打开逐页图文工作区」。选择已有分页稿和素材配置，或从空白页开始；可逐页编辑文字、选择或上传素材、按需生成插画，保存排版后预览并导出整组。工作区记录保存在主题 `source/小红书图文-工作区.json`，图片和 ZIP 保存在 `publish/xhs-editor/`，原分页稿不会被改写。生成期间该主题的编辑和导出暂停；页面修改后需要重新排版才能导出。

网页逐页工作区需要上述本机图片环境。已有的正文快速卡片预览仍可使用。生成的内容需要逐页审阅。

## 热点看板

点击「热点看板」并手动刷新，可查看知微舆论场汇总的微博、B 站和小红书热榜。每个平台显示获取时间和来源链接，链接可能指向搜索结果。数据只保存在当前页面；平台刷新失败时保留当前页面上次成功的结果并标记。此功能不自动创建主题或生成文章。
