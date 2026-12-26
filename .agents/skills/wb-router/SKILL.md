---
name: wb-router
description: 当用户主要需要建立工作台上下文、定位任务/知识库/业务仓，或维护工作台规则与路由时使用。功能开发和缺陷修复由 dev-flow 负责完整流程；仅在需要判断仓库或任务归属时由 dev-flow 调用本 skill。
---

# 工作台入口与路由

工作台的第一站：先建立工作台上下文，再决定需求进哪个仓、走哪条流水线。本 skill 只负责入口收敛和路由，不直接替代业务 skill。

## 一、建立上下文

1. 读取工作台根目录 `AGENTS.md`，理解工作台边界。
2. 读取 `task/registry.md`，判断是否命中热任务，获取路由提示。
3. 读取 `kb/README.md` 和相关子目录，确认业务仓或系统上下文。
4. 需求涉及业务仓时，先确认是否是明确业务需求；不是业务需求时，不改 `business-repo/`。

### 用户明确要求新建或进入任务

明确要求新建、进入或切换任务时，按 [`wb-handoff` 的任务定位与会话绑定规则](../wb-handoff/SKILL.md#一定位任务目录)执行。

## 二、路由

HR 插件负责工作台快捷命令。用户调用 `$hr:task` 时按 HR 插件 Skill 执行任务创建或进入流程；其他 HR 命令由插件内相应 Skill 处理。普通对话查阅任务登记中的路由提示。

命中明确业务需求时，进入对应业务仓并读取该仓自己的 `AGENTS.md` 入口说明；未命中时，只在工作台层面补充任务、知识库或规则。

普通对话的关键词、任务目录、业务仓和能力路由统一查阅 [`task/registry.md`](../../../task/registry.md#路由提示)；维护普通路由时只更新该文件。HR 插件命令维护见 [`tools/hr-plugin/README.md`](../../../tools/hr-plugin/README.md)。

## 三、开发类需求的硬路由

后端改动、前端页面、跨端功能这类开发需求：统一按 `dev-flow` 推进需求沟通、方案设计、实现迭代和交付；有独立目标与验收标准的专项使用 `task/projects/{任务编号}_{主题}/` 建档，编号按工作台任务规则分配，同日多任务递增 36 进制序号。所有已有专项目录均已统一为新版编号。设计方案放任务目录 `plans/` 下的独立文档，由 README 索引。持续日常事项中的小型开发可继续使用 `task/daily/{任务编号}_{slug}/` 上下文，过程记录留在 daily 目录；需要单独交付时从 daily 衍生专项并互链。具体后端、前端、验证细则按需读取 references。

## 四、配套 references

| 文件 | 用途 | 何时读 |
| --- | --- | --- |
| `references/business-request-loop.md` | 业务需求闭环流程 | 命中业务需求，要从需求一路做到沉淀 |
| `references/business-generation-checklist.md` | 业务仓生成验收与沉淀清单，含 dev-flow 全 skill 路由表 | 进入业务仓前、生成后验收、子仓接入检查 |
| `references/task-readme.md` | 工作台任务 README 模板 | 新建或延续 `task/projects/{任务编号}_slug/` 目录 |
| `references/task-review.md` | 工作台任务复盘模板 | 任务收口时写复盘 |

## 输出要求

- 给出命中的业务仓或工作台目录。
- 说明是否需要读取额外规则（项目上下文见 `dev-flow-tools-repo`）。
- 路由不清楚时，先补充任务登记或痛点记录，不要盲目改业务仓。

## 工作原则

- 默认把工作台作为能力沉淀层，而不是业务实现层。
- 业务需求完成后，判断是否需要更新 `task/`、`kb/`、`~/.agents/skills/` 或 `script/`；skill 就在工作台仓库里，`make commit` 一起提交，改动经 `~/.agents` 外链同步给所有接入方。
- 连续两轮没有识别清楚用户意图时，记录到 `task/pain-points.md`，并考虑优化路由或 skill。
- 工作台说明类文档只在 `docs/` 平铺；模板、清单和工作流跟着对应 skill 的 `references/` 走。
- 工作台文档使用中文，专业术语和业务术语可保留英文。
