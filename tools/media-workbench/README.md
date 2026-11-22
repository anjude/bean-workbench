# 工作台管理界面

工作台级图形界面项目。首个模块为自媒体工作台，包含主题稿件编辑、公众号排版预览/草稿箱和小红书 3:4 图文卡片导出。后续管理能力按独立需求设计接入。

## 启动

在工作台仓库根目录运行：

```sh
python3 tools/media-workbench/media_workbench/server.py
```

默认在浏览器打开 `http://127.0.0.1:8766`，按 `Ctrl+C` 停止。可用 `--port 端口号` 更换端口，`--no-browser` 仅启动服务不自动打开浏览器。服务只绑定回环地址，不向局域网提供访问；变更接口校验本机 Host/Origin。

需要 Python 3.9+；应用本身仅使用 Python 标准库。公众号排版和草稿箱复用 `.agents/skills/bn-tools-format-flow/` 与 `.agents/skills/bn-tools-publish-flow/`。公众号草稿提交需要既有公众号本机凭证和账号 API 权限。

## 内容与产物

- 直接读写 `task/beannote/topics/`，不创建独立内容库。
- 公众号读取 `发布稿_公众号.md`，兼容现有单稿 `发布稿.md`；小红书读取 `发布稿_小红书.md`。
- 新主题会创建 README 和两个平台 Markdown 文件。
- formatter HTML 与本地预览写入主题 `publish/media-workbench/`；封面副本与草稿回执写入主题 `publish/`。
- 小红书图文卡片输出到主题 `publish/xhs-cards/`。
- 公众号草稿操作是显式按钮触发；主题内正文图片和选择的封面由既有上传脚本处理。应用没有公开发布操作；同主题已有 pending 或 accepted 回执会阻止重复创建。
- 首版不接入大模型，不提供小红书直发。

## 任务与方案

- 开发任务：[QBL2 工作台管理界面](../../task/dev-flow/QBL2_workbench-admin-ui/README.md)
- 首版方案：[工作台管理界面首版方案](../../task/dev-flow/QBL2_workbench-admin-ui/plans/工作台管理界面首版方案.md)
- 开源项目参考：[参考仓库索引](../../task/dev-flow/QBL2_workbench-admin-ui/plans/开源项目参考索引.md)
