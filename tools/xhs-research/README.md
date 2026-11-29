# 小红书内容研究工具

这组工具用于从公开笔记中学习内容形式，及保存人工挑选的参考作品。工作台通过 Git 子模块固定上游代码，保留其各自 LICENSE；首次检出后需要初始化子模块：

```sh
git submodule update --init --depth 1 tools/xhs-research/MediaCrawler tools/xhs-research/XHS-Downloader
```

| 项目 | 本地目录 | 许可与用途 |
| --- | --- | --- |
| [MediaCrawler](https://github.com/NanmiCoder/MediaCrawler) | `tools/xhs-research/MediaCrawler/` | 非商业学习使用许可证 1.1；仅少量学习研究，禁止商业用途和大规模采集。 |
| [XHS-Downloader](https://github.com/JoeanAmier/XHS-Downloader) | `tools/xhs-research/XHS-Downloader/` | GPL-3.0；按链接下载人工挑选的公开作品素材。 |

## 使用前

1. 先读子模块内的 README、LICENSE 和安全说明。上游会变化，定期更新前重新检查许可证与功能。
2. MediaCrawler 需要用户自行按上游文档安装依赖、登录并配置少量关键词采集；不要把 Cookie、登录态、凭证、代理配置提交到 Git。
3. XHS-Downloader 需要用户按上游说明启动，手动选择公开笔记链接；下载素材保留来源链接和作者标识，不直接改成自有素材发布。
4. 遇到登录验证、访问限制或频率限制立即停止，不启用代理池、指纹伪装、验证码规避等绕过措施。
5. 输出数据仅用于内容形式学习。MediaCrawler 的研究结果若要直接用于商业营销，先向作者确认是否需要书面授权；原帖内容、图片和评论仍受原作者及平台规则约束。

## 单篇图文与评论采集

收到人工挑选的小红书笔记链接后，可运行工作台封装脚本。它使用 MediaCrawler 子模块、正常浏览器登录流程和单篇 detail 模式；默认最多读取 200 条一级评论，并读取可访问的二级回复及笔记图片：

```sh
python3 tools/xhs-research/xhs_study.py '从小红书分享菜单复制的完整笔记链接'
```

首次运行按 MediaCrawler README 安装 `uv` 与依赖，并按其中的 Chrome CDP 指引启用远程调试、在官方页面登录。需要时在正常浏览器窗口完成登录；脚本不代填凭证。遇到登录验证、验证码、账号安全提示或访问限制就停止，不使用代理、指纹伪装或验证码规避。可以用 `--max-comments N` 调低或提高一级评论上限（1–1000），用 `--no-replies` 关闭二级回复，用 `--no-images` 关闭图片下载。评论受当前账号权限、帖子状态和平台返回影响，数量上限只是停止阈值，不代表结果完整。

每次结果写入 `tools/xhs-research/data/runs/` 下独立目录：`study.json` 保存笔记文字、互动数和评论文本；`crawler-output/xhs/media/` 保存笔记图像。输出不保留昵称、用户 ID、登录令牌或完整分享链接。完整性应结合笔记显示的评论数与本轮采集数判断，不把评论样本当作代表性调查。

操作流程与预发布内容边界见 [xhs-tools-content-research](../../.agents/skills/xhs-tools-content-research/SKILL.md)。不在本目录放采集数据；按次保存精选样本到当前内容任务的 `content/`，记录来源链接与采集日期。
