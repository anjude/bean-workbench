# No Prose：参考资料复核续记

## 范围和结果

- 共清点 224 个 skill Markdown（排除虚拟环境依赖）；修改前 1,283,876 字节，修改后 1,247,531 字节。
- 本轮实质审读并修改 6 份参考资料：3 份自然写作、2 份内容编辑规则及 1 份排版说明。另阅读 IMA 入口及笔记、知识库子模块；其余文件仅清点和扫描重复语句，尚未逐句评审。
- 保留作者观点、必要事实、置顶留言、独立复核和权限边界。旧禁词、固定标点和无根据的示例不再作为机械规则。

## 文件变化

| 文件 | 修改前字节 | 修改后字节 |
| --- | ---: | ---: |
| [banned-words.md](../../../.agents/skills/tools-natural-writing/references/banned-words.md) | 19,723 | 1,939 |
| [structures.md](../../../.agents/skills/tools-natural-writing/references/structures.md) | 5,464 | 1,190 |
| [examples.md](../../../.agents/skills/tools-natural-writing/references/examples.md) | 14,448 | 1,511 |
| [writing-rules.md](../../../.agents/skills/bn-tools-edit-flow/references/writing-rules.md) | 14,356 | 13,076 |
| [article-modules.md](../../../.agents/skills/bn-tools-edit-flow/references/article-modules.md) | 4,333 | 4,269 |
| [layout.md](../../../.agents/skills/bn-tools-format-flow/references/layout.md) | 4,597 | 4,591 |

## 本轮判断与验证

- 自然写作参考资料改为结合语境的线索及正反例，保留真实对比、角色方言、技术精度与事实核查；不得为自然感编造观点、数字或经历。
- beannote 的重复免责声明和子 Agent 检查细则分别指向公共模块和写作检查清单；正文必要事实、独立复核、平台留言、用户原意均保留。
- 排版说明原称接口草稿只能用文字链接，与当前入口及代码冲突。实际本地运行验证 card 生成卡片标签、text 不生成；草稿接口及微信端显示仍需后续实测。
- 公众号发布模块 8 个离线测试通过；使用替身，不调用微信。文本规则的正反场景只做静态核对，并未进行模型输出对照。
- `make check` 仍有既有的 2 项 skill 命名和 12 条文档链接问题；`git diff --check` 通过。
- 本机有 mlx_lm 程序，但目前发现的本地权重用于音乐、图像或语音，没有发现可用的离线文字模型。没有连接外部服务；完整盲态消融、跨厂商评判和真实文章的模型改写对照尚未进行。
- 本轮前原文及 SHA-256 保存于 [备份清单](33-no-prose-backups/manifest.json)，包括原有未提交状态；`.backup` 不作为活动规则。

## 全量文件索引

索引表示统计过路径及大小，不代表逐条完成审读。

| 文件 | 修改前字节 | 修改后字节 | 本轮状态 |
| --- | ---: | ---: | --- |
| [.agents/skills/bn-tools-edit-flow/SKILL.md](../../../.agents/skills/bn-tools-edit-flow/SKILL.md) | 6,891 | 6,891 | 已索引，待逐项复核 |
| [.agents/skills/bn-tools-edit-flow/references/article-modules.md](../../../.agents/skills/bn-tools-edit-flow/references/article-modules.md) | 4,333 | 4,269 | 实质复核并修改 |
| [.agents/skills/bn-tools-edit-flow/references/writing-rules.md](../../../.agents/skills/bn-tools-edit-flow/references/writing-rules.md) | 14,356 | 13,076 | 实质复核并修改 |
| [.agents/skills/bn-tools-edit-flow/references/xiaohongshu-images.md](../../../.agents/skills/bn-tools-edit-flow/references/xiaohongshu-images.md) | 2,100 | 2,100 | 已索引，待逐项复核 |
| [.agents/skills/bn-tools-edit-flow/references/xiaohongshu.md](../../../.agents/skills/bn-tools-edit-flow/references/xiaohongshu.md) | 2,293 | 2,293 | 已索引，待逐项复核 |
| [.agents/skills/bn-tools-format-flow/SKILL.md](../../../.agents/skills/bn-tools-format-flow/SKILL.md) | 10,177 | 10,177 | 已索引，待逐项复核 |
| [.agents/skills/bn-tools-format-flow/references/cover-visual-reference.md](../../../.agents/skills/bn-tools-format-flow/references/cover-visual-reference.md) | 2,341 | 2,341 | 已索引，待逐项复核 |
| [.agents/skills/bn-tools-format-flow/references/layout.md](../../../.agents/skills/bn-tools-format-flow/references/layout.md) | 4,597 | 4,591 | 实质复核并修改 |
| [.agents/skills/bn-tools-format-flow/references/wechat-interactions.md](../../../.agents/skills/bn-tools-format-flow/references/wechat-interactions.md) | 1,997 | 1,997 | 已索引，待逐项复核 |
| [.agents/skills/bn-tools-format-flow/references/xiaohongshu-cards.md](../../../.agents/skills/bn-tools-format-flow/references/xiaohongshu-cards.md) | 2,344 | 2,344 | 已索引，待逐项复核 |
| [.agents/skills/bn-tools-publish-flow/SKILL.md](../../../.agents/skills/bn-tools-publish-flow/SKILL.md) | 8,597 | 8,597 | 已索引，待逐项复核 |
| [.agents/skills/bn-tools-publish-flow/references/production-flow.md](../../../.agents/skills/bn-tools-publish-flow/references/production-flow.md) | 7,753 | 7,753 | 已索引，待逐项复核 |
| [.agents/skills/bn-tools-publish-flow/references/troubleshooting.md](../../../.agents/skills/bn-tools-publish-flow/references/troubleshooting.md) | 1,290 | 1,290 | 已索引，待逐项复核 |
| [.agents/skills/dev-flow/SKILL.md](../../../.agents/skills/dev-flow/SKILL.md) | 13,332 | 13,332 | 已索引，待逐项复核 |
| [.agents/skills/dev-flow/references/00-plan/code-design.md](../../../.agents/skills/dev-flow/references/00-plan/code-design.md) | 10,365 | 10,365 | 已索引，待逐项复核 |
| [.agents/skills/dev-flow/references/00-plan/design.md](../../../.agents/skills/dev-flow/references/00-plan/design.md) | 9,743 | 9,743 | 已索引，待逐项复核 |
| [.agents/skills/dev-flow/references/00-plan/requirements.md](../../../.agents/skills/dev-flow/references/00-plan/requirements.md) | 2,765 | 2,765 | 已索引，待逐项复核 |
| [.agents/skills/dev-flow/references/00-plan/solution-example.md](../../../.agents/skills/dev-flow/references/00-plan/solution-example.md) | 24,322 | 24,322 | 已索引，待逐项复核 |
| [.agents/skills/dev-flow/references/00-plan/solution-template.md](../../../.agents/skills/dev-flow/references/00-plan/solution-template.md) | 22,269 | 22,269 | 已索引，待逐项复核 |
| [.agents/skills/dev-flow/references/01-backend/development.md](../../../.agents/skills/dev-flow/references/01-backend/development.md) | 19,585 | 19,585 | 已索引，待逐项复核 |
| [.agents/skills/dev-flow/references/01-backend/field-design-norms.md](../../../.agents/skills/dev-flow/references/01-backend/field-design-norms.md) | 8,740 | 8,740 | 已索引，待逐项复核 |
| [.agents/skills/dev-flow/references/02-frontend/development.md](../../../.agents/skills/dev-flow/references/02-frontend/development.md) | 25,415 | 25,415 | 已索引，待逐项复核 |
| [.agents/skills/dev-flow/references/02-frontend/ui-ux-handbook.md](../../../.agents/skills/dev-flow/references/02-frontend/ui-ux-handbook.md) | 18,211 | 18,211 | 已索引，待逐项复核 |
| [.agents/skills/dev-flow/references/03-delivery/verification-and-delivery.md](../../../.agents/skills/dev-flow/references/03-delivery/verification-and-delivery.md) | 9,737 | 9,737 | 已索引，待逐项复核 |
| [.agents/skills/dev-flow/references/README.md](../../../.agents/skills/dev-flow/references/README.md) | 2,598 | 2,598 | 已索引，待逐项复核 |
| [.agents/skills/dev-flow-tools-db-query/SKILL.md](../../../.agents/skills/dev-flow-tools-db-query/SKILL.md) | 4,739 | 4,739 | 已索引，待逐项复核 |
| [.agents/skills/dev-flow-tools-repo/SKILL.md](../../../.agents/skills/dev-flow-tools-repo/SKILL.md) | 13,904 | 13,904 | 已索引，待逐项复核 |
| [.agents/skills/dev-flow-tools-svg-assets/SKILL.md](../../../.agents/skills/dev-flow-tools-svg-assets/SKILL.md) | 3,672 | 3,672 | 已索引，待逐项复核 |
| [.agents/skills/finance-tools-investment/SKILL.md](../../../.agents/skills/finance-tools-investment/SKILL.md) | 8,720 | 8,720 | 已索引，待逐项复核 |
| [.agents/skills/finance-tools-investment/references/日报模板.md](../../../.agents/skills/finance-tools-investment/references/日报模板.md) | 3,925 | 3,925 | 已索引，待逐项复核 |
| [.agents/skills/finance-tools-investment/references/标的记录卡模板.md](../../../.agents/skills/finance-tools-investment/references/标的记录卡模板.md) | 2,413 | 2,413 | 已索引，待逐项复核 |
| [.agents/skills/finance-tools-investment/references/理财策略.md](../../../.agents/skills/finance-tools-investment/references/理财策略.md) | 4,839 | 4,839 | 已索引，待逐项复核 |
| [.agents/skills/finance-tools-investment/scripts/README.md](../../../.agents/skills/finance-tools-investment/scripts/README.md) | 2,204 | 2,204 | 已索引，待逐项复核 |
| [.agents/skills/lemo-opuscar/SKILL.md](../../../.agents/skills/lemo-opuscar/SKILL.md) | 3,391 | 3,391 | 已索引，待逐项复核 |
| [.agents/skills/lemo-opuscar/SOURCE.md](../../../.agents/skills/lemo-opuscar/SOURCE.md) | 1,480 | 1,480 | 已索引，待逐项复核 |
| [.agents/skills/superone-mcp-install/SKILL.md](../../../.agents/skills/superone-mcp-install/SKILL.md) | 3,168 | 3,168 | 已索引，待逐项复核 |
| [.agents/skills/tools-article-illustration/ASSETS-LICENSE.md](../../../.agents/skills/tools-article-illustration/ASSETS-LICENSE.md) | 1,164 | 1,164 | 已索引，待逐项复核 |
| [.agents/skills/tools-article-illustration/SKILL.md](../../../.agents/skills/tools-article-illustration/SKILL.md) | 5,598 | 5,598 | 已索引，待逐项复核 |
| [.agents/skills/tools-article-illustration/references/defaults.md](../../../.agents/skills/tools-article-illustration/references/defaults.md) | 1,551 | 1,551 | 已索引，待逐项复核 |
| [.agents/skills/tools-article-illustration/references/delivery.md](../../../.agents/skills/tools-article-illustration/references/delivery.md) | 3,072 | 3,072 | 已索引，待逐项复核 |
| [.agents/skills/tools-article-illustration/references/prompt-contract.md](../../../.agents/skills/tools-article-illustration/references/prompt-contract.md) | 5,677 | 5,677 | 已索引，待逐项复核 |
| [.agents/skills/tools-article-illustration/references/sample-index.md](../../../.agents/skills/tools-article-illustration/references/sample-index.md) | 3,982 | 3,982 | 已索引，待逐项复核 |
| [.agents/skills/tools-article-illustration/references/style-catalog.md](../../../.agents/skills/tools-article-illustration/references/style-catalog.md) | 5,359 | 5,359 | 已索引，待逐项复核 |
| [.agents/skills/tools-article-illustration/references/styles/bookshelf-handdrawn.md](../../../.agents/skills/tools-article-illustration/references/styles/bookshelf-handdrawn.md) | 1,469 | 1,469 | 已索引，待逐项复核 |
| [.agents/skills/tools-article-illustration/references/styles/chalkboard.md](../../../.agents/skills/tools-article-illustration/references/styles/chalkboard.md) | 1,346 | 1,346 | 已索引，待逐项复核 |
| [.agents/skills/tools-article-illustration/references/styles/cream-pixel-comic.md](../../../.agents/skills/tools-article-illustration/references/styles/cream-pixel-comic.md) | 912 | 912 | 已索引，待逐项复核 |
| [.agents/skills/tools-article-illustration/references/styles/data-tickets.md](../../../.agents/skills/tools-article-illustration/references/styles/data-tickets.md) | 1,302 | 1,302 | 已索引，待逐项复核 |
| [.agents/skills/tools-article-illustration/references/styles/duotone-swimlane.md](../../../.agents/skills/tools-article-illustration/references/styles/duotone-swimlane.md) | 1,300 | 1,300 | 已索引，待逐项复核 |
| [.agents/skills/tools-article-illustration/references/styles/editorial-collage.md](../../../.agents/skills/tools-article-illustration/references/styles/editorial-collage.md) | 1,229 | 1,229 | 已索引，待逐项复核 |
| [.agents/skills/tools-article-illustration/references/styles/editorial.md](../../../.agents/skills/tools-article-illustration/references/styles/editorial.md) | 831 | 831 | 已索引，待逐项复核 |
| [.agents/skills/tools-article-illustration/references/styles/engineering-sketch.md](../../../.agents/skills/tools-article-illustration/references/styles/engineering-sketch.md) | 1,236 | 1,236 | 已索引，待逐项复核 |
| [.agents/skills/tools-article-illustration/references/styles/engineering.md](../../../.agents/skills/tools-article-illustration/references/styles/engineering.md) | 1,310 | 1,310 | 已索引，待逐项复核 |
| [.agents/skills/tools-article-illustration/references/styles/flat-cartoon.md](../../../.agents/skills/tools-article-illustration/references/styles/flat-cartoon.md) | 1,257 | 1,257 | 已索引，待逐项复核 |
| [.agents/skills/tools-article-illustration/references/styles/highlighter-notes.md](../../../.agents/skills/tools-article-illustration/references/styles/highlighter-notes.md) | 1,306 | 1,306 | 已索引，待逐项复核 |
| [.agents/skills/tools-article-illustration/references/styles/illustrated-encyclopedia.md](../../../.agents/skills/tools-article-illustration/references/styles/illustrated-encyclopedia.md) | 1,759 | 1,759 | 已索引，待逐项复核 |
| [.agents/skills/tools-article-illustration/references/styles/isometric.md](../../../.agents/skills/tools-article-illustration/references/styles/isometric.md) | 1,236 | 1,236 | 已索引，待逐项复核 |
| [.agents/skills/tools-article-illustration/references/styles/metro-wayfinding.md](../../../.agents/skills/tools-article-illustration/references/styles/metro-wayfinding.md) | 834 | 834 | 已索引，待逐项复核 |
| [.agents/skills/tools-article-illustration/references/styles/paper-cut-theater.md](../../../.agents/skills/tools-article-illustration/references/styles/paper-cut-theater.md) | 838 | 838 | 已索引，待逐项复核 |
| [.agents/skills/tools-article-illustration/references/styles/pixel-art.md](../../../.agents/skills/tools-article-illustration/references/styles/pixel-art.md) | 874 | 874 | 已索引，待逐项复核 |
| [.agents/skills/tools-article-illustration/references/styles/technical-cutaway.md](../../../.agents/skills/tools-article-illustration/references/styles/technical-cutaway.md) | 802 | 802 | 已索引，待逐项复核 |
| [.agents/skills/tools-article-illustration/references/styles/warm-paper-knowledge.md](../../../.agents/skills/tools-article-illustration/references/styles/warm-paper-knowledge.md) | 987 | 987 | 已索引，待逐项复核 |
| [.agents/skills/tools-article-illustration/references/styles/whiteboard.md](../../../.agents/skills/tools-article-illustration/references/styles/whiteboard.md) | 1,382 | 1,382 | 已索引，待逐项复核 |
| [.agents/skills/tools-backend-auth/SKILL.md](../../../.agents/skills/tools-backend-auth/SKILL.md) | 3,402 | 3,402 | 已索引，待逐项复核 |
| [.agents/skills/tools-content-maintenance/SKILL.md](../../../.agents/skills/tools-content-maintenance/SKILL.md) | 12,535 | 12,535 | 已索引，待逐项复核 |
| [.agents/skills/tools-content-maintenance/references/image-spec.md](../../../.agents/skills/tools-content-maintenance/references/image-spec.md) | 4,158 | 4,158 | 已索引，待逐项复核 |
| [.agents/skills/tools-editable-diagrams/SKILL.md](../../../.agents/skills/tools-editable-diagrams/SKILL.md) | 3,613 | 3,613 | 已索引，待逐项复核 |
| [.agents/skills/tools-editable-diagrams/references/export-and-files.md](../../../.agents/skills/tools-editable-diagrams/references/export-and-files.md) | 2,242 | 2,242 | 已索引，待逐项复核 |
| [.agents/skills/tools-editable-diagrams/references/style-spec.md](../../../.agents/skills/tools-editable-diagrams/references/style-spec.md) | 3,103 | 3,103 | 已索引，待逐项复核 |
| [.agents/skills/tools-editable-diagrams/references/use-cases.md](../../../.agents/skills/tools-editable-diagrams/references/use-cases.md) | 2,883 | 2,883 | 已索引，待逐项复核 |
| [.agents/skills/tools-editable-diagrams/references/xml-and-layout.md](../../../.agents/skills/tools-editable-diagrams/references/xml-and-layout.md) | 4,581 | 4,581 | 已索引，待逐项复核 |
| [.agents/skills/tools-html-document/SKILL.md](../../../.agents/skills/tools-html-document/SKILL.md) | 4,157 | 4,157 | 已索引，待逐项复核 |
| [.agents/skills/tools-ima/SKILL.md](../../../.agents/skills/tools-ima/SKILL.md) | 16,465 | 16,465 | 入口或子模块已阅读，未修改 |
| [.agents/skills/tools-ima/knowledge-base/SKILL.md](../../../.agents/skills/tools-ima/knowledge-base/SKILL.md) | 19,130 | 19,130 | 入口或子模块已阅读，未修改 |
| [.agents/skills/tools-ima/knowledge-base/references/api.md](../../../.agents/skills/tools-ima/knowledge-base/references/api.md) | 27,510 | 27,510 | 已索引，待逐项复核 |
| [.agents/skills/tools-ima/notes/SKILL.md](../../../.agents/skills/tools-ima/notes/SKILL.md) | 11,535 | 11,535 | 入口或子模块已阅读，未修改 |
| [.agents/skills/tools-ima/notes/references/api.md](../../../.agents/skills/tools-ima/notes/references/api.md) | 16,154 | 16,154 | 已索引，待逐项复核 |
| [.agents/skills/tools-image-upload/SKILL.md](../../../.agents/skills/tools-image-upload/SKILL.md) | 3,003 | 3,003 | 已索引，待逐项复核 |
| [.agents/skills/tools-music-generation/SKILL.md](../../../.agents/skills/tools-music-generation/SKILL.md) | 1,790 | 1,790 | 已索引，待逐项复核 |
| [.agents/skills/tools-natural-writing/SKILL.md](../../../.agents/skills/tools-natural-writing/SKILL.md) | 3,316 | 3,316 | 已索引，待逐项复核 |
| [.agents/skills/tools-natural-writing/references/banned-words.md](../../../.agents/skills/tools-natural-writing/references/banned-words.md) | 19,723 | 1,939 | 实质复核并修改 |
| [.agents/skills/tools-natural-writing/references/examples.md](../../../.agents/skills/tools-natural-writing/references/examples.md) | 14,448 | 1,511 | 实质复核并修改 |
| [.agents/skills/tools-natural-writing/references/structures.md](../../../.agents/skills/tools-natural-writing/references/structures.md) | 5,464 | 1,190 | 实质复核并修改 |
| [.agents/skills/tools-personal-todos/SKILL.md](../../../.agents/skills/tools-personal-todos/SKILL.md) | 3,013 | 3,013 | 已索引，待逐项复核 |
| [.agents/skills/tools-srt-whiteboard-animation/SKILL.md](../../../.agents/skills/tools-srt-whiteboard-animation/SKILL.md) | 14,036 | 14,036 | 已索引，待逐项复核 |
| [.agents/skills/tools-srt-whiteboard-animation/SOURCE.md](../../../.agents/skills/tools-srt-whiteboard-animation/SOURCE.md) | 495 | 495 | 已索引，待逐项复核 |
| [.agents/skills/tools-srt-whiteboard-animation/references/narration-subtitles.md](../../../.agents/skills/tools-srt-whiteboard-animation/references/narration-subtitles.md) | 4,418 | 4,418 | 已索引，待逐项复核 |
| [.agents/skills/tools-superone/SKILL.md](../../../.agents/skills/tools-superone/SKILL.md) | 4,395 | 4,395 | 已索引，待逐项复核 |
| [.agents/skills/tools-wechat-article-reader/CHANGELOG.md](../../../.agents/skills/tools-wechat-article-reader/CHANGELOG.md) | 921 | 921 | 已索引，待逐项复核 |
| [.agents/skills/tools-wechat-article-reader/SKILL.md](../../../.agents/skills/tools-wechat-article-reader/SKILL.md) | 3,636 | 3,636 | 已索引，待逐项复核 |
| [.agents/skills/tools-wechat-article-reader/references/setup.md](../../../.agents/skills/tools-wechat-article-reader/references/setup.md) | 7,316 | 7,316 | 已索引，待逐项复核 |
| [.agents/skills/tools-weixin-docs/SKILL.md](../../../.agents/skills/tools-weixin-docs/SKILL.md) | 16,481 | 16,481 | 已索引，待逐项复核 |
| [.agents/skills/tools-weixin-docs/references/tools.md](../../../.agents/skills/tools-weixin-docs/references/tools.md) | 16,494 | 16,494 | 已索引，待逐项复核 |
| [.agents/skills/tools-weixin-docs/references/workflows.md](../../../.agents/skills/tools-weixin-docs/references/workflows.md) | 11,819 | 11,819 | 已索引，待逐项复核 |
| [.agents/skills/tools-whiteboard-illustration/SKILL.md](../../../.agents/skills/tools-whiteboard-illustration/SKILL.md) | 2,363 | 2,363 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-announcement-analysis/README.md](../../../.agents/skills/tools-xingyao-announcement-analysis/README.md) | 6,678 | 6,678 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-announcement-analysis/SKILL.md](../../../.agents/skills/tools-xingyao-announcement-analysis/SKILL.md) | 3,807 | 3,807 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-announcement-analysis/references/announcement_categories.md](../../../.agents/skills/tools-xingyao-announcement-analysis/references/announcement_categories.md) | 8,193 | 8,193 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/README.md](../../../.agents/skills/tools-xingyao-api/README.md) | 6,678 | 6,678 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/SKILL.md](../../../.agents/skills/tools-xingyao-api/SKILL.md) | 15,028 | 15,028 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/adj_factor.md](../../../.agents/skills/tools-xingyao-api/references/adj_factor.md) | 2,292 | 2,292 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/announcement_bond.md](../../../.agents/skills/tools-xingyao-api/references/announcement_bond.md) | 1,865 | 1,865 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/announcement_bond_list.md](../../../.agents/skills/tools-xingyao-api/references/announcement_bond_list.md) | 1,746 | 1,746 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/announcement_fund.md](../../../.agents/skills/tools-xingyao-api/references/announcement_fund.md) | 1,865 | 1,865 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/announcement_fund_list.md](../../../.agents/skills/tools-xingyao-api/references/announcement_fund_list.md) | 1,737 | 1,737 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/announcement_stock.md](../../../.agents/skills/tools-xingyao-api/references/announcement_stock.md) | 1,893 | 1,893 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/announcement_stock_list.md](../../../.agents/skills/tools-xingyao-api/references/announcement_stock_list.md) | 1,763 | 1,763 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/appendix.md](../../../.agents/skills/tools-xingyao-api/references/appendix.md) | 27,375 | 27,375 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/balance_sheet.md](../../../.agents/skills/tools-xingyao-api/references/balance_sheet.md) | 11,421 | 11,421 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/bj_code_mapping.md](../../../.agents/skills/tools-xingyao-api/references/bj_code_mapping.md) | 1,078 | 1,078 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/block_trading.md](../../../.agents/skills/tools-xingyao-api/references/block_trading.md) | 1,702 | 1,702 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/cash_flow.md](../../../.agents/skills/tools-xingyao-api/references/cash_flow.md) | 9,987 | 9,987 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/daily_code_info.md](../../../.agents/skills/tools-xingyao-api/references/daily_code_info.md) | 848 | 848 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/daily_code_list.md](../../../.agents/skills/tools-xingyao-api/references/daily_code_list.md) | 685 | 685 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/dividend.md](../../../.agents/skills/tools-xingyao-api/references/dividend.md) | 2,415 | 2,415 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/equity_pledge_freeze.md](../../../.agents/skills/tools-xingyao-api/references/equity_pledge_freeze.md) | 2,370 | 2,370 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/equity_restricted.md](../../../.agents/skills/tools-xingyao-api/references/equity_restricted.md) | 1,764 | 1,764 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/equity_structure.md](../../../.agents/skills/tools-xingyao-api/references/equity_structure.md) | 4,315 | 4,315 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/etf_daily_iopv.md](../../../.agents/skills/tools-xingyao-api/references/etf_daily_iopv.md) | 1,404 | 1,404 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/etf_fund_nav.md](../../../.agents/skills/tools-xingyao-api/references/etf_fund_nav.md) | 2,001 | 2,001 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/etf_fund_share.md](../../../.agents/skills/tools-xingyao-api/references/etf_fund_share.md) | 1,780 | 1,780 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/etf_pcf.md](../../../.agents/skills/tools-xingyao-api/references/etf_pcf.md) | 5,025 | 5,025 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/exchange_index_constituent.md](../../../.agents/skills/tools-xingyao-api/references/exchange_index_constituent.md) | 1,540 | 1,540 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/exchange_index_weight.md](../../../.agents/skills/tools-xingyao-api/references/exchange_index_weight.md) | 1,590 | 1,590 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/future_code_list.md](../../../.agents/skills/tools-xingyao-api/references/future_code_list.md) | 625 | 625 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/hist_code_list.md](../../../.agents/skills/tools-xingyao-api/references/hist_code_list.md) | 926 | 926 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/history_stock_status.md](../../../.agents/skills/tools-xingyao-api/references/history_stock_status.md) | 1,890 | 1,890 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/holder_num.md](../../../.agents/skills/tools-xingyao-api/references/holder_num.md) | 1,599 | 1,599 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/income.md](../../../.agents/skills/tools-xingyao-api/references/income.md) | 7,965 | 7,965 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/industry_base_info.md](../../../.agents/skills/tools-xingyao-api/references/industry_base_info.md) | 1,464 | 1,464 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/industry_constituent.md](../../../.agents/skills/tools-xingyao-api/references/industry_constituent.md) | 1,551 | 1,551 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/industry_daily.md](../../../.agents/skills/tools-xingyao-api/references/industry_daily.md) | 1,669 | 1,669 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/industry_weight.md](../../../.agents/skills/tools-xingyao-api/references/industry_weight.md) | 1,355 | 1,355 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/kline.md](../../../.agents/skills/tools-xingyao-api/references/kline.md) | 1,744 | 1,744 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/kzz_call.md](../../../.agents/skills/tools-xingyao-api/references/kzz_call.md) | 1,125 | 1,125 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/kzz_call_explanation.md](../../../.agents/skills/tools-xingyao-api/references/kzz_call_explanation.md) | 1,575 | 1,575 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/kzz_conv.md](../../../.agents/skills/tools-xingyao-api/references/kzz_conv.md) | 1,593 | 1,593 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/kzz_conv_change.md](../../../.agents/skills/tools-xingyao-api/references/kzz_conv_change.md) | 1,961 | 1,961 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/kzz_corr.md](../../../.agents/skills/tools-xingyao-api/references/kzz_corr.md) | 1,837 | 1,837 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/kzz_issuance.md](../../../.agents/skills/tools-xingyao-api/references/kzz_issuance.md) | 5,747 | 5,747 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/kzz_put.md](../../../.agents/skills/tools-xingyao-api/references/kzz_put.md) | 1,125 | 1,125 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/kzz_put_call_item.md](../../../.agents/skills/tools-xingyao-api/references/kzz_put_call_item.md) | 3,008 | 3,008 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/kzz_put_explanation.md](../../../.agents/skills/tools-xingyao-api/references/kzz_put_explanation.md) | 1,799 | 1,799 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/kzz_share.md](../../../.agents/skills/tools-xingyao-api/references/kzz_share.md) | 1,539 | 1,539 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/kzz_suspend.md](../../../.agents/skills/tools-xingyao-api/references/kzz_suspend.md) | 1,481 | 1,481 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/login.md](../../../.agents/skills/tools-xingyao-api/references/login.md) | 617 | 617 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/logout.md](../../../.agents/skills/tools-xingyao-api/references/logout.md) | 256 | 256 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/long_hu_bang.md](../../../.agents/skills/tools-xingyao-api/references/long_hu_bang.md) | 1,873 | 1,873 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/margin_detail.md](../../../.agents/skills/tools-xingyao-api/references/margin_detail.md) | 1,925 | 1,925 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/margin_summary.md](../../../.agents/skills/tools-xingyao-api/references/margin_summary.md) | 1,315 | 1,315 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/option_basic_info.md](../../../.agents/skills/tools-xingyao-api/references/option_basic_info.md) | 1,897 | 1,897 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/option_code_list.md](../../../.agents/skills/tools-xingyao-api/references/option_code_list.md) | 639 | 639 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/option_mon_ctr_specs.md](../../../.agents/skills/tools-xingyao-api/references/option_mon_ctr_specs.md) | 1,553 | 1,553 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/option_std_ctr_specs.md](../../../.agents/skills/tools-xingyao-api/references/option_std_ctr_specs.md) | 2,471 | 2,471 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/profit_express.md](../../../.agents/skills/tools-xingyao-api/references/profit_express.md) | 3,231 | 3,231 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/profit_notice.md](../../../.agents/skills/tools-xingyao-api/references/profit_notice.md) | 2,020 | 2,020 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/right_issue.md](../../../.agents/skills/tools-xingyao-api/references/right_issue.md) | 2,681 | 2,681 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/share_holder.md](../../../.agents/skills/tools-xingyao-api/references/share_holder.md) | 1,767 | 1,767 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/snapshot.md](../../../.agents/skills/tools-xingyao-api/references/snapshot.md) | 1,928 | 1,928 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/stock_basic_info.md](../../../.agents/skills/tools-xingyao-api/references/stock_basic_info.md) | 1,362 | 1,362 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/trading_calendar.md](../../../.agents/skills/tools-xingyao-api/references/trading_calendar.md) | 615 | 615 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/treasury_yield.md](../../../.agents/skills/tools-xingyao-api/references/treasury_yield.md) | 1,288 | 1,288 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-api/references/专项工具环境.md](../../../.agents/skills/tools-xingyao-api/references/专项工具环境.md) | 2,344 | 2,344 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-etf-dca/README.md](../../../.agents/skills/tools-xingyao-etf-dca/README.md) | 6,678 | 6,678 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-etf-dca/SKILL.md](../../../.agents/skills/tools-xingyao-etf-dca/SKILL.md) | 6,471 | 6,471 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-etf-dca/references/etf_dca_guide.md](../../../.agents/skills/tools-xingyao-etf-dca/references/etf_dca_guide.md) | 3,104 | 3,104 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-factor-analysis/README.md](../../../.agents/skills/tools-xingyao-factor-analysis/README.md) | 6,678 | 6,678 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-factor-analysis/SKILL.md](../../../.agents/skills/tools-xingyao-factor-analysis/SKILL.md) | 11,220 | 11,220 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-factor-analysis/references/factor_analysis_algorithms.md](../../../.agents/skills/tools-xingyao-factor-analysis/references/factor_analysis_algorithms.md) | 17,524 | 17,524 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-fundamental-analysis/README.md](../../../.agents/skills/tools-xingyao-fundamental-analysis/README.md) | 6,678 | 6,678 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-fundamental-analysis/SKILL.md](../../../.agents/skills/tools-xingyao-fundamental-analysis/SKILL.md) | 17,868 | 17,868 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-fundamental-analysis/references/fundamental_analysis_guide.md](../../../.agents/skills/tools-xingyao-fundamental-analysis/references/fundamental_analysis_guide.md) | 10,180 | 10,180 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-technical-analysis/README.md](../../../.agents/skills/tools-xingyao-technical-analysis/README.md) | 6,678 | 6,678 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-technical-analysis/SKILL.md](../../../.agents/skills/tools-xingyao-technical-analysis/SKILL.md) | 9,753 | 9,753 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-technical-analysis/references/technical_analysis_guide.md](../../../.agents/skills/tools-xingyao-technical-analysis/references/technical_analysis_guide.md) | 33,126 | 33,126 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-watchlist/README.md](../../../.agents/skills/tools-xingyao-watchlist/README.md) | 6,678 | 6,678 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-watchlist/SKILL.md](../../../.agents/skills/tools-xingyao-watchlist/SKILL.md) | 4,301 | 4,301 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-watchlist/references/cli_reference.md](../../../.agents/skills/tools-xingyao-watchlist/references/cli_reference.md) | 2,924 | 2,924 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-watchlist/references/data_fields.md](../../../.agents/skills/tools-xingyao-watchlist/references/data_fields.md) | 2,030 | 2,030 | 已索引，待逐项复核 |
| [.agents/skills/tools-xingyao-watchlist/references/database_schema.md](../../../.agents/skills/tools-xingyao-watchlist/references/database_schema.md) | 2,008 | 2,008 | 已索引，待逐项复核 |
| [.agents/skills/utools-plugin-dev/README.md](../../../.agents/skills/utools-plugin-dev/README.md) | 3,493 | 3,493 | 已索引，待逐项复核 |
| [.agents/skills/utools-plugin-dev/SKILL.md](../../../.agents/skills/utools-plugin-dev/SKILL.md) | 14,947 | 14,947 | 已索引，待逐项复核 |
| [.agents/skills/utools-plugin-dev/references/api-reference/ai.md](../../../.agents/skills/utools-plugin-dev/references/api-reference/ai.md) | 8,735 | 8,735 | 已索引，待逐项复核 |
| [.agents/skills/utools-plugin-dev/references/api-reference/copy.md](../../../.agents/skills/utools-plugin-dev/references/api-reference/copy.md) | 2,307 | 2,307 | 已索引，待逐项复核 |
| [.agents/skills/utools-plugin-dev/references/api-reference/db.md](../../../.agents/skills/utools-plugin-dev/references/api-reference/db.md) | 11,029 | 11,029 | 已索引，待逐项复核 |
| [.agents/skills/utools-plugin-dev/references/api-reference/events.md](../../../.agents/skills/utools-plugin-dev/references/api-reference/events.md) | 8,470 | 8,470 | 已索引，待逐项复核 |
| [.agents/skills/utools-plugin-dev/references/api-reference/features.md](../../../.agents/skills/utools-plugin-dev/references/api-reference/features.md) | 4,237 | 4,237 | 已索引，待逐项复核 |
| [.agents/skills/utools-plugin-dev/references/api-reference/ffmpeg.md](../../../.agents/skills/utools-plugin-dev/references/api-reference/ffmpeg.md) | 3,976 | 3,976 | 已索引，待逐项复核 |
| [.agents/skills/utools-plugin-dev/references/api-reference/input.md](../../../.agents/skills/utools-plugin-dev/references/api-reference/input.md) | 4,508 | 4,508 | 已索引，待逐项复核 |
| [.agents/skills/utools-plugin-dev/references/api-reference/payment.md](../../../.agents/skills/utools-plugin-dev/references/api-reference/payment.md) | 2,671 | 2,671 | 已索引，待逐项复核 |
| [.agents/skills/utools-plugin-dev/references/api-reference/redirect.md](../../../.agents/skills/utools-plugin-dev/references/api-reference/redirect.md) | 4,395 | 4,395 | 已索引，待逐项复核 |
| [.agents/skills/utools-plugin-dev/references/api-reference/schedule.md](../../../.agents/skills/utools-plugin-dev/references/api-reference/schedule.md) | 5,296 | 5,296 | 已索引，待逐项复核 |
| [.agents/skills/utools-plugin-dev/references/api-reference/screen.md](../../../.agents/skills/utools-plugin-dev/references/api-reference/screen.md) | 10,017 | 10,017 | 已索引，待逐项复核 |
| [.agents/skills/utools-plugin-dev/references/api-reference/sharp.md](../../../.agents/skills/utools-plugin-dev/references/api-reference/sharp.md) | 6,970 | 6,970 | 已索引，待逐项复核 |
| [.agents/skills/utools-plugin-dev/references/api-reference/simulate.md](../../../.agents/skills/utools-plugin-dev/references/api-reference/simulate.md) | 2,622 | 2,622 | 已索引，待逐项复核 |
| [.agents/skills/utools-plugin-dev/references/api-reference/system.md](../../../.agents/skills/utools-plugin-dev/references/api-reference/system.md) | 13,741 | 13,741 | 已索引，待逐项复核 |
| [.agents/skills/utools-plugin-dev/references/api-reference/ubrowser.md](../../../.agents/skills/utools-plugin-dev/references/api-reference/ubrowser.md) | 33,443 | 33,443 | 已索引，待逐项复核 |
| [.agents/skills/utools-plugin-dev/references/api-reference/window.md](../../../.agents/skills/utools-plugin-dev/references/api-reference/window.md) | 27,965 | 27,965 | 已索引，待逐项复核 |
| [.agents/skills/utools-plugin-dev/references/development/custom-window.md](../../../.agents/skills/utools-plugin-dev/references/development/custom-window.md) | 9,905 | 9,905 | 已索引，待逐项复核 |
| [.agents/skills/utools-plugin-dev/references/development/mcp.md](../../../.agents/skills/utools-plugin-dev/references/development/mcp.md) | 3,068 | 3,068 | 已索引，待逐项复核 |
| [.agents/skills/utools-plugin-dev/references/development/plugin-architecture.md](../../../.agents/skills/utools-plugin-dev/references/development/plugin-architecture.md) | 8,330 | 8,330 | 已索引，待逐项复核 |
| [.agents/skills/utools-plugin-dev/references/development/plugin-json.md](../../../.agents/skills/utools-plugin-dev/references/development/plugin-json.md) | 14,670 | 14,670 | 已索引，待逐项复核 |
| [.agents/skills/utools-plugin-dev/references/development/preload.md](../../../.agents/skills/utools-plugin-dev/references/development/preload.md) | 5,491 | 5,491 | 已索引，待逐项复核 |
| [.agents/skills/utools-plugin-dev/references/development/storage.md](../../../.agents/skills/utools-plugin-dev/references/development/storage.md) | 4,770 | 4,770 | 已索引，待逐项复核 |
| [.agents/skills/utools-plugin-selfcheck/SKILL.md](../../../.agents/skills/utools-plugin-selfcheck/SKILL.md) | 16,118 | 16,118 | 已索引，待逐项复核 |
| [.agents/skills/wb-handoff/SKILL.md](../../../.agents/skills/wb-handoff/SKILL.md) | 13,727 | 13,727 | 已索引，待逐项复核 |
| [.agents/skills/wb-handoff/references/handoff-template.md](../../../.agents/skills/wb-handoff/references/handoff-template.md) | 2,481 | 2,481 | 已索引，待逐项复核 |
| [.agents/skills/wb-handoff/references/process-template.md](../../../.agents/skills/wb-handoff/references/process-template.md) | 1,690 | 1,690 | 已索引，待逐项复核 |
| [.agents/skills/wb-handoff/references/session-continuation.md](../../../.agents/skills/wb-handoff/references/session-continuation.md) | 7,714 | 7,714 | 已索引，待逐项复核 |
| [.agents/skills/wb-router/SKILL.md](../../../.agents/skills/wb-router/SKILL.md) | 9,904 | 9,904 | 已索引，待逐项复核 |
| [.agents/skills/wb-router/references/business-generation-checklist.md](../../../.agents/skills/wb-router/references/business-generation-checklist.md) | 5,189 | 5,189 | 已索引，待逐项复核 |
| [.agents/skills/wb-router/references/business-request-loop.md](../../../.agents/skills/wb-router/references/business-request-loop.md) | 658 | 658 | 已索引，待逐项复核 |
| [.agents/skills/wb-router/references/task-readme.md](../../../.agents/skills/wb-router/references/task-readme.md) | 468 | 468 | 已索引，待逐项复核 |
| [.agents/skills/wb-router/references/task-review.md](../../../.agents/skills/wb-router/references/task-review.md) | 407 | 407 | 已索引，待逐项复核 |
| [.agents/skills/wb-skill-refactor/SKILL.md](../../../.agents/skills/wb-skill-refactor/SKILL.md) | 9,254 | 9,254 | 已索引，待逐项复核 |
| [.agents/skills/wb-skill-refactor/references/workbench-evolution.md](../../../.agents/skills/wb-skill-refactor/references/workbench-evolution.md) | 794 | 794 | 已索引，待逐项复核 |
| [.agents/skills/wb-wechat-anti-revoke/SKILL.md](../../../.agents/skills/wb-wechat-anti-revoke/SKILL.md) | 4,065 | 4,065 | 已索引，待逐项复核 |
| [.agents/skills/wb-wechat-local/SKILL.md](../../../.agents/skills/wb-wechat-local/SKILL.md) | 5,698 | 5,698 | 已索引，待逐项复核 |
| [.agents/skills/xhs-tools-content-research/SKILL.md](../../../.agents/skills/xhs-tools-content-research/SKILL.md) | 4,608 | 4,608 | 已索引，待逐项复核 |
| [.agents/skills/xhs-tools-content-research/references/tools.md](../../../.agents/skills/xhs-tools-content-research/references/tools.md) | 2,455 | 2,455 | 已索引，待逐项复核 |
| [.agents/skills/yupi-skill/README.md](../../../.agents/skills/tools-yupi-perspective/README.md) | 10,049 | 10,049 | 已索引，待逐项复核 |
| [.agents/skills/yupi-skill/SKILL.md](../../../.agents/skills/tools-yupi-perspective/SKILL.md) | 3,677 | 3,677 | 已索引，待逐项复核 |
| [.agents/skills/yupi-skill/references/identity.md](../../../.agents/skills/tools-yupi-perspective/references/identity.md) | 3,720 | 3,720 | 已索引，待逐项复核 |
| [.agents/skills/yupi-skill/references/knowledge-sources.md](../../../.agents/skills/tools-yupi-perspective/references/knowledge-sources.md) | 2,360 | 2,360 | 已索引，待逐项复核 |
| [.agents/skills/yupi-skill/references/voice.md](../../../.agents/skills/tools-yupi-perspective/references/voice.md) | 3,862 | 3,862 | 已索引，待逐项复核 |
