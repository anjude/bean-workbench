# QCH1 Superone MCP 扩展大鹅便签

## 目标

扩展 Superone MCP，逐步覆盖大鹅便签的主要内容和操作，让 Agent 能使用这些能力，已有模块在大鹅便签小程序和 uTools 端展示；物品由 MCP 管理并在小程序查看。

## 范围

- `business-repo/backend-superone`：MCP 和相关后端能力的主要改动位置。
- `business-repo/uni-gnotes`：大鹅便签小程序中的内容展示。
- `business-repo/utools-gnotes`：已有主题、清单和近期任务的展示；不新增物品管理页面。
- 根据实际接口影响核对 `business-repo/frontend-contracts`。
- 基于现有大鹅便签功能和 MCP 实现梳理覆盖清单、使用场景和缺口。

## 边界

清单、清单执行记录及历史、近期任务、主题与记录的查询和写入操作纳入范围，包括删除；物品及图片上传的具体接入方式、两端展示范围和验收标准继续讨论，方案确认后再进入实现。

## 当前状态

后端基础 MCP 与年度目标 MCP 已推送至 `dev`（最新 `970d563`）；uTools 工具声明已在本地补齐并通过相关验证，尚未提交或部署。uTools 工具发现与小程序目标端待联调。详见 [开发记录](process/03-开发与迭代.md)。

## 相关任务

- [QB71 Superone Agent 接入与私有 Skill 同步](../QB71_backend-superone-mcp/README.md)：现有 MCP 接入基础。
- [QBT1 大鹅便签维护](../../daily/QBT1_douliu-notes-maintenance/README.md)：产品日常维护。
- [QCG1 大鹅便签重构](../QCG1_utools-superone-refactor/README.md)：uTools 端相关工作。

## 待办

- 按授权部署后端 test，再验证真实 MCP 客户端和小程序中的物品及图片展示。

## 方案索引

[MCP 扩展方案](plans/MCP扩展方案.html)：覆盖工具、权限、图片上传、两端页面与验证。


## 沉淀候选

待梳理可复用的 MCP 能力及跨端契约经验。
