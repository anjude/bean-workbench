---
name: so
description: 使用 Superone MCP 管理近期任务、目标、主题记录、物品、清单、组织和 Skill。用户提出 Superone 相关操作时使用。
---

# Superone MCP

`$hr:so` 使用当前会话已连接的 `superone` MCP。单独调用时展示能力；带具体要求时按用户原意选工具。读取可直接执行。创建或更新等写入按用户当前明确要求执行；删除前核对目标、说明影响并取得确认。

## 近期任务

日常待办优先交给 `$hr:todo`。复杂查询和其他近期任务操作可在本命令完成。用 `list_recent_tasks` 分页查询，默认只展示置顶任务；用户要求全部时取消置顶筛选。用 `get_recent_task` 查看详情；用 `create_recent_task`、`update_recent_task`、`delete_recent_task` 管理任务。状态为 `1` 待处理、`2` 进行中、`3` 已完成、`4` 已取消。

## 目标

用 `list_goals`、`get_goal` 查询，用 `create_goal`、`update_goal`、`delete_goal` 管理。年度目标 `quarter=0`。创建时缺少年份、标题或优先级等必需信息就询问；更新前读取目标并保留其他字段。

## 主题、记录与物品

用 `list_topics`、`get_topic`、`create_topic`、`update_topic`、`delete_topic` 管理主题；用 `list_topic_logs` 及对应 CRUD 工具管理记录与跟进。先确认已知类型映射，不猜枚举。删除记录会连带删除跟进，删除前说明影响并取得确认。

用 `list_items`、`get_item` 和物品 CRUD 工具管理物品。需要分类时先读取 `list_item_categories`。删除前核对名称与 ID 并取得确认。图片仅在用户要求时通过 `upload_image` 上传其指定文件。

## 清单与执行记录

用 `list_checklists`、`get_checklist` 和清单 CRUD 工具。更新整份项目列表时保留未要求变更的步骤。用执行记录工具查询或管理清单执行；写入前读取关联清单或记录，只登记实际完成或用户明确跳过的步骤。删除清单或执行历史前核对对象、说明影响并取得确认。

## 组织与 Skill

组织查询使用 `list_organizations`、`list_organization_members`。用户明确要求时可创建组织、生成邀请或接受用户提供的邀请；邀请令牌只返回给用户，不写入文件或日志。

Skill 查询使用 `list_skills`、`get_skill`。创建或更新远端 Skill 需用户明确要求；更新前读取完整内容和 revision，写入后核验返回版本。删除远端 Skill 前读取并核对目标、说明影响并取得确认。

所有写入后读取或检查实际结果。回复优先显示名称、标题和结果，不展示无关内部 ID 或敏感信息。
