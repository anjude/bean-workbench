# 上游来源与许可

- 上游项目：[Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar)
- 上游 Agent Skill：[plugin/skills/lemo-opuscar/SKILL.md](https://github.com/lemomo-ai/lemo-opuscar/blob/439b98af08b04400f8fd8a8dd19cd773c0c96532/plugin/skills/lemo-opuscar/SKILL.md)
- Skill 与安装脚本的固定来源提交：`439b98af08b04400f8fd8a8dd19cd773c0c96532`，2026-11-26。安装脚本会获取运行时库，影片工程需另记实际库的 `git rev-parse HEAD`，不能把运行时 `main` 当作固定版本。
- 官方许可：[LICENSE](https://github.com/lemomo-ai/lemo-opuscar/blob/439b98af08b04400f8fd8a8dd19cd773c0c96532/LICENSE)

本工作台的 `SKILL.md` 是基于上游 Agent Skill 编写的中文 Codex 入口适配版，已调整措辞并增加工作台的授权、事实来源和成本记录规则。上游文档按 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) 发布；权利人另行允许为制作影片而阅读、遵循、复制和改编这些文档，并允许商业影片作者商业使用自己制作的影片。该授权不自动覆盖第三方素材、商标、人物形象、模型服务或声音样本，制作时须分别核对来源条款。

`scripts/setup.sh` 是上游项目的原始安装脚本，按 MIT 许可保留；许可文本和版权归属见 [`LICENSES/MIT.txt`](LICENSES/MIT.txt)。本工作台不复制上游风格文档、示例影片或素材库；使用时由安装脚本按需获取上游库。
