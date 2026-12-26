# 长期日常任务

`task/daily/` 保存需要长期跟进的产品、项目或个人工作事项。它与一次性专项任务并列，允许事项在不同回合涉及研究、运营、维护或代码开发。

## 使用方式

1. 用户明确要求「新建任务」时，为该事项建立新的稳定 slug 子目录；查本目录与 `task/registry.md` 用于确定职责、选择不冲突的 slug 和添加路由，不得因已有类似事项而复用旧目录。用户说「进入 / 继续已有任务」时，才查找并沿用既有上下文。
2. 新事项建立编号与稳定 slug 子目录：`task/daily/{任务编号}_{slug}/README.md`，编号按 `AGENTS.md` 的任务编号规则分配，并在登记中加入热任务路由。普通的后续事项沿用当前任务，不按日期重复建目录。
3. README 维护目标、职责范围、当前状态、待办和专项任务链接；按需添加 `plans/`、`process/`、`handoff/`。过程记录按 `wb-handoff` 的格式维护。
4. 无代码事项直接在 daily 上下文推进。持续的小型开发也可以留在这里，按 `dev-flow` 的需求沟通、轻量设计、实现迭代和交付要求完成，并将过程记录写在 daily 任务目录。
5. 当某件事有独立目标、验收标准或需要单独交付时，衍生 `task/projects/{任务编号}_{主题}/` 专项任务；专项 README 与 daily README 双向链接，详细方案和过程留在专项任务。daily 保留长期索引与待办。
6. 如果整个 daily 事项已变成边界清晰的一次性项目，可以将任务目录整体迁入 `task/projects/`，同步更新 registry、路由和所有引用；不要只迁代码而丢失过程与交接记录。

## 任务目录建议

```text
task/daily/{任务编号}_{slug}/
├── README.md       # 长期职责、状态、待办与专项任务索引
├── plans/          # 按主题记录的方案，仅需要时创建
├── process/        # 阶段过程记录，仅需要时创建
└── handoff/        # 跨会话交接，仅需要时创建
```

日常任务 README 模板：

```markdown
# {任务编号} {事项名称}

## 目标
长期希望持续推进的结果。

## 范围
- 长期负责的事项与资源。

## 当前状态
当前进展和待办。

## 专项任务
- 暂无
```

开发流程入口仍是 `.agents/skills/dev-flow/SKILL.md`。使用 daily 目录不改变开发阶段要求，只是让连续小改动共用长期上下文；独立专项的方案、验收与交付在其 dev-flow 目录收口。

## 路由提示

- 提到「躺平大鹅」功能反馈、体验优化或缺陷：进入 `task/daily/QCK2_chill-goose-daily/README.md`，既有功能日常记录见 `task/daily/QB81_gknow/README.md`，内容维护见 `task/daily/QBF1_gknow-content-maintenance/README.md`。

- 提到「大鹅便签」（原豆流便签）维护、功能反馈、体验优化或缺陷：新建日常入口见 `task/daily/QCK3_goose-notes-daily/README.md`，既有维护记录见 `task/daily/QCI1_goose-notes-maintenance/README.md`、`task/daily/QBT1_douliu-notes-maintenance/README.md`；检查清单执行页逐项跳过专项继续使用 `task/projects/QBQ1_douliu-notes-miniprogram/README.md`。

- 提到微信重点联系人名单、增删关注或按需查看：进入 `task/daily/QC31_wechat-contacts/README.md`。
