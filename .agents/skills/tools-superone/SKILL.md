---
name: tools-superone
metadata:
description: 通过 Superone MCP 管理近期任务、目标、主题记录、物品、清单、组织和 Skill。用户以「so」唤起，或明确提出这些操作时使用。
---

# Superone MCP

`$hr:so` 使用当前会话已连接的 Superone MCP。单独调用时简要展示能力；带具体需求时按用户原意选择工具。读取可直接执行。新增、更新和邀请等写入按当前明确要求执行；删除先核对目标和影响，再请用户确认。快捷待办与收集入口由 HR 插件的 `$hr:todo`、`$hr:capture` 提供。

## 近期任务

- 用 `list_recent_tasks` 分页查询，可按关键词、状态和优先级筛选。默认只展示置顶任务：筛选 `top` 非零的结果，并继续翻页直到找到足够结果或到达列表末尾。用户明确要求查看全部任务时取消置顶筛选。
- 用 `get_recent_task` 查看详情；用 `create_recent_task`、`update_recent_task` 和 `delete_recent_task` 新建、更新或删除任务。新建需要标题和优先级。若优先级含义不明，沿用用户给出的值或先询问，不自行定义。
- 状态值为 `1` 待处理、`2` 进行中、`3` 已完成、`4` 已取消。展示时间戳时转为用户本地时区。

## 目标

- 用 `list_goals` 按年份、季度、状态、类型、优先级或关键词查询，用 `get_goal` 查看详情和关键结果。
- 用 `create_goal`、`update_goal` 和 `delete_goal` 新建、更新或删除目标。年度目标的 `quarter` 设为 `0`。创建时若必填的年份、标题或优先级无法从上下文确定，询问缺失项。
- 更新关键结果时先读取当前目标，保留用户未要求修改的内容。不要猜测目标状态、类型或优先级的枚举含义。

## 主题与记录

- 用 `list_topics` 和 `get_topic` 查询主题，用 `create_topic`、`update_topic` 和 `delete_topic` 管理主题。
- 用 `list_topic_logs` 查询主题、物品、近期任务或目标下的记录。查询需提供 `topic_ids` 和 `topic_types`；使用当前会话或项目资料中已确认的类型映射，不猜枚举值。
- 用 `create_topic_log`、`update_topic_log` 和 `delete_topic_log` 管理记录和跟进。删除一条记录会连同其全部跟进一起删除；调用删除工具前先说明影响并取得用户确认。

## 物品与图片

- 用 `list_items` 查询物品，用 `get_item` 查看详情；用 `create_item`、`update_item` 和 `delete_item` 管理物品。
- 需要分类时先用 `list_item_categories` 读取分类 ID，不猜分类值。创建物品的 `start_time` 和 `status` 为必填项；缺少业务含义时询问用户。
- `upload_image` 支持 JPEG、PNG、GIF 和 WebP，文件最大 10 MiB。读取用户指定的本地图片并以 Base64 上传；只把返回 URL 用于用户要求的操作。
- 删除物品前核对名称和 ID，并取得用户确认。

## 清单与执行记录

- 用 `list_checklists` 按标题关键词浏览清单，用 `get_checklist` 读取完整内容。
- 用户要求创建清单时，用 `create_checklist` 写入标题和步骤。编辑前先读取现有清单；调用 `update_checklist` 传入项目列表时必须保留未要求变更的步骤，因为接口会按整份列表更新。
- 用户明确要求删除清单时，先核对清单 ID 和标题并取得确认，再用 `delete_checklist`。
- 用 `list_checklist_executions` 查询执行记录；用 `list_checklist_execution_history` 查指定清单的历史；用 `get_checklist_execution` 读取一条记录。
- 创建或更新执行记录前先读取关联清单或记录。`mode=1` 为正常执行，`mode=2` 为分步执行；`status=1` 为进行中，`status=2` 为已完成。只有实际完成或用户明确跳过的步骤才写入总结、确认时间和跳过标记。时间字段使用 Unix 秒。
- 用 `delete_checklist_execution` 删除执行历史前，核对记录 ID 并取得用户确认。

## 组织

- 用 `list_organizations` 查询当前账号所属组织，用 `list_organization_members` 查询指定组织成员。
- 用户明确要求时，用 `create_organization` 创建组织，用 `create_organization_invite` 为指定组织生成邀请，或用 `accept_organization_invite` 接受用户提供的邀请令牌。
- 邀请令牌七天有效且只能使用一次。只在用户要求时生成或使用；令牌只返回给用户，不写入文件、日志或无关回复。

## Skill 管理

- Skill 分类未确定时先查当前会话中可用的 MCP 说明或项目资料，不猜分类名。用 `list_skills` 浏览指定分类，用 `get_skill` 读取完整文件包。
- 用户明确要求创建或上传 Skill 时，读取用户选定目录中的文件，按相对路径将完整文件包编码为 Base64，再调用 `save_skill`。排除凭证、机器配置、缓存和临时文件。新建时省略 `skill_id` 和 `revision`，完成后核对返回的名称、ID、分类、摘要和版本。
- 更新远端 Skill 前，按 ID 调用 `get_skill` 读取当前完整文件包和 `revision`。仅在用户明确授权更新时，以最新版本和完整文件包调用 `save_skill`，并核对返回结果。
- 删除远端 Skill 前，读取并核对目标 ID 和版本，说明删除对象并取得用户确认，再调用 `delete_skill`。
- 本地 Skill 编辑与远端上传是两项操作。用户只要求修改本地文件时，不上传。

## 通用执行规则

- 只调用完成当前要求所需的 MCP 工具。写入后读取或检查工具返回的实际结果，再向用户报告。
- 删除近期任务、目标、主题、记录、物品、清单、执行记录或 Skill 都先核对唯一目标并取得确认。删除主题会连带删除其记录，删除记录会连带删除其跟进；先说明这些影响。
- 不在回复或日志中展示账号内部 ID、邀请令牌及其他无关敏感信息。必要的业务对象 ID 可用于区分目标，面向用户优先显示标题或名称。
