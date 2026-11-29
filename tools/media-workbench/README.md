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
- 小红书图文卡片输出到主题 `publish/xhs-cards/`。
- 公众号草稿操作是显式按钮触发；主题内正文图片经 Superone 图片接口转换为微信 HTTPS URL，封面经后端上传为永久素材，草稿由 Superone 后端提交。应用没有公开发布操作；同主题已有 pending 或 accepted 回执会阻止重复创建。
- 首版不接入大模型，不提供小红书直发。

## 任务与方案

- 开发任务：[QBL2 工作台管理界面](../../task/dev-flow/QBL2_workbench-admin-ui/README.md)
- 首版方案：[工作台管理界面首版方案](../../task/dev-flow/QBL2_workbench-admin-ui/plans/工作台管理界面首版方案.md)
- 开源项目参考：[参考仓库索引](../../task/dev-flow/QBL2_workbench-admin-ui/plans/开源项目参考索引.md)
