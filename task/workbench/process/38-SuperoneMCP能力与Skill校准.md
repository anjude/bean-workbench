# Superone MCP 能力与 Skill 校准 · 过程记录

- 任务目录：`task/workbench/`
- 阶段：38 Skill 能力同步
- 时间：2026-12-26

## 做了什么

- 对照当前会话暴露的 Superone MCP 工具，重写 `tools-superone` 的对象路由和操作规则，补齐近期任务、目标、主题与记录、物品、清单执行、组织和 Skill 管理。
- 同步 `#so` 命令说明、工作台 Skill 清单和任务路由提示。
- 验证 `#so` 仍路由到 `tools-superone`，命令索引 JSON 和 Skill YAML frontmatter 可解析。

## 得到的结论

- 近期任务支持创建、更新和删除；此前 Skill 中的只读限制已过时：`.agents/skills/tools-superone/SKILL.md`
- 删除主题会连同记录删除，删除记录会连同跟进删除；规则已写入对应操作说明：`.agents/skills/tools-superone/SKILL.md`
- Skill Creator 的 `quick_validate.py` 因环境缺少 PyYAML 未能运行；改用 Ruby YAML 解析完成 frontmatter 校验。

## 被推翻的判断

- 近期任务只能查询，清单不能删除 → 当前 MCP 工具清单含任务创建、更新、删除及清单删除接口：当前会话工具声明

## 待核 / 没答上来

- 无
