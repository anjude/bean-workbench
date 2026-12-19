# 视频制作 Skill 收敛至 Lemo

## 背景与决定

用户决定一般影片制作使用 Lemo-Opuscar；后续明确补充 SRT 白板动画 Skill 保留。仅原产品视频 Skill 从活跃目录和路由撤下；归档产品视频样片仍会调用 `.agents/vendor/product-video/`，因此保留该源码和许可文件作为历史依赖。

## 实施

- 新增 `.agents/skills/lemo-opuscar/` 中文入口、上游来源说明、固定来源的安装脚本和 MIT 许可证文本。
- 新入口按需下载上游风格库，不复制其 CC BY-NC 风格文档和示例影片；每支影片在最后一次依赖安装或库更新后记录实际运行库提交号，复现时使用独立 checkout。
- 更新 `AGENTS.md`、工作台目录说明、`dev-flow` 与 `wb-router` 路由、业务仓生成清单、`task/registry.md` 和 `script/check-workbench.py`；恢复 SRT Skill 全部跟踪文件，并重建其本机依赖环境。
- `task/registry.md` 原有鹅游戏内容改动保持不变，仅增加视频 Skill 路由变更。

## 验收

- `.agents/skills/` 中保留 Lemo 一般影片入口和 SRT 白板动画专用入口；产品视频 Skill 已撤下。
- `sh -n .agents/skills/lemo-opuscar/scripts/setup.sh` 通过。
- `python3 -m py_compile script/check-workbench.py` 通过。
- `make check` 未通过：必需文件检查通过；Skill 命名报错为既有未跟踪目录 `yupi-skill`；另有 7 条失效链接位于本次未修改的鹅游戏任务和日常任务文件中。本次改动未新增缺失文件或失效链接。恢复白板 Skill 后已按 `prepare_env.py` 重建依赖，NumPy、OpenCV、PyAV、Pillow 均安装成功。
- 旧产品视频 Skill 名称只保留在本方案、历史过程文档、归档样片索引和历史 vendor 说明中；SRT 白板动画保持活跃路由。
