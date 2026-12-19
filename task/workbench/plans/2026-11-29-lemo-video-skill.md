# 工作台统一使用 Lemo-Opuscar 视频 Skill

## 目标

按用户“我们只保留 Lemo”的决定，把一般影片制作入口统一为 Lemo-Opuscar，并保留已有 SRT 白板动画专用 Skill。只移除原软件产品视频入口，并同步所有当前路由、目录清单和结构检查脚本。

## 现状与依据

- 工作台当前有 `dev-flow-tools-product-video` 和 `tools-srt-whiteboard-animation` 两个视频相关 Skill；用户确认白板动画 Skill 保留。
- Lemo-Opuscar 官方提供可复制给其他 Agent 的 plugin Skill；skill 使用 setup 脚本按需拉取稀疏库和安装渲染依赖。
- 上游 LICENSE 将文档列为 CC BY-NC 4.0，同时明确授予按文档制作商业影片的额外权限；影片作者可商业使用自己制作的影片。工作台只保存必要的 Skill 入口与官方安装脚本，不镜像整套风格文档和示例影片，实际工作时从上游库按其条款读取。
- `task/registry.md` 有用户未提交修改，更新时只触碰视频路由行，保留其他差异。

## 方案

1. 新增 `.agents/skills/lemo-opuscar/`，目录与 `SKILL.md` 名称一致，作为明确适配 Lemo-Opuscar 的第三方平台 Skill；入口中文化并标明上游、许可证、用途、系统要求和调用边界，保留固定提交的上游 setup 脚本；在最后一次依赖安装或库更新之后记录每支影片实际运行库的 Git 提交号；复现时用独立 checkout 按该提交检出，避免把可变 `main` 当成固定版本或改动共享库。
2. 删除 `.agents/skills/dev-flow-tools-product-video/`；保留 `.agents/skills/tools-srt-whiteboard-animation/` 作为 SRT 专用入口。保留 `.agents/vendor/product-video/` 和来源说明，因为归档样片仍调用它。
3. 更新 `AGENTS.md`、`.agents/README.md`、`docs/workspace.md`、`dev-flow`、`wb-router` 与 `business-generation-checklist.md` 的当前 Skill 清单与路由；历史过程记录和归档样片依赖保留原名。
4. 更新 `task/registry.md` 当前视频路由，但保留用户已有的其他未提交改动；更新 `script/check-workbench.py` 必需文件清单和平台适配命名例外。复制 Lemo 上游 setup 脚本时同时保留 MIT 许可证与版权归属；共享入口只保留精简中文说明并链接官方文档，不镜像其 CC BY-NC 文档库。
5. 跑 `make check` 验证目录、frontmatter、相对链接和所需文件清单；逐项扫描当前文档中的旧入口引用，确认仅历史记录与历史任务保留。

## 验收标准

- `.agents/skills/` 中保留两个视频能力入口：一般影片制作 `lemo-opuscar`、SRT 白板动画 `tools-srt-whiteboard-animation`。
- Skill 名称与目录一致，中文入口说明可从任何项目调用；上游库与依赖仍按需安装。
- 新制影片路由到 Lemo，SRT 白板动画路由到专用 Skill；旧产品视频 Skill 的历史过程和产片归档不删除、不改写；仍被归档工程直接调用的产品视频上游快照保留，但不再是活跃 Skill。
- 新增/恢复的 Skill 路径、名称和链接检查通过；`git diff --check` 无空白错误。全仓 `make check` 的既存命名问题与失效链接单独记录，不由本次改动顺手修改。
