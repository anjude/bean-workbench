# 工作台工具

| 工具 | 职责 | 入口 |
| --- | --- | --- |
| [来源采集器](source-collector/README.md) | 视频下载、字幕提取与本地转写、来源包和任务管理 | `hr video`、`hr collect` |
| [浏览器采集插件](source-collector-extension/README.md) | Chrome 内批量采集 B 站字幕并导出 ZIP | 加载该目录的 `dist/` |
| [小红书研究工具](xhs-research/README.md) | `xhs_study.py` 按单篇链接整理笔记图文与可访问评论；MediaCrawler 小规模内容采样；XHS-Downloader 保存人工挑选的作品素材 | `python3 tools/xhs-research/xhs_study.py <笔记链接>` |
| [本机音乐生成](yue2/README.md) | YuE2 歌曲、说唱与纯音乐生成 | `python3 tools/yue2/music.py generate` |
| [本机图片生成](local-image/README.md) | Z-Image Turbo 轻量预览和图片生成 | `python3 tools/local-image/generate.py` |
| [工作台管理界面](media-workbench/README.md) | 可扩展的工作台级图形界面；首版支持主题稿件编辑、公众号预览/草稿箱和小红书卡片导出 | `python3 tools/media-workbench/media_workbench/server.py` |

工作台自有工具源代码由工作台管理；第三方源码以独立 Git 子模块保留上游版本和 LICENSE。虚拟环境、媒体、数据库和构建产物不进入 Git。业务仓消费标准资料，保持各自的业务职责。
