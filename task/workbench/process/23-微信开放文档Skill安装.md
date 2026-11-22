# 微信开放文档 Skill 安装 · 过程记录

- 任务目录：`task/workbench/`
- 阶段：日常维护
- 时间：2026-11-18

## 做了什么

- 按用户指定的 SkillHub 包安装 `@tencent-adm/weixin-docs`，并按工作台命名约定规范化为 `.agents/skills/tools-weixin-docs/`（上游版本 `1.2.0`）。
- 审阅 Skill 说明及 `scripts/wxdoc.mjs`，确认脚本仅向 `developers.weixin.qq.com` 发起只读文档请求，不使用 API Key。
- 将 Skill 加入根目录清单、工作台日常维护索引和 `wb-router` 微信生态文档路由。
- 使用 `codex mcp add wx-doc --url https://developers.weixin.qq.com/doc/mcp` 配置全局只读 MCP，并通过 `codex mcp get wx-doc` 确认已启用、传输类型为 Streamable HTTP。

## 得到的结论

- Skill 名称为 `tools-weixin-docs`，提供官方文档和 FAQ 检索；Codex MCP 服务端名称为 `wx-doc`：`.agents/skills/tools-weixin-docs/SKILL.md`、`.agents/skills/tools-weixin-docs/agents/openai.yaml`。
- SkillHub 下载包包含 `wxdoc.mjs` 只读 HTTP 兜底脚本：`.agents/skills/tools-weixin-docs/scripts/wxdoc.mjs`。

## 被推翻的判断

- 无。

## 待核 / 没答上来

- MCP 配置已确认；当前会话工具列表尚未出现 `wx-doc`，需在 Codex 重新加载配置后确认可调用。
