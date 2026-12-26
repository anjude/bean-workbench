# MCP 开发检查

- [x] Trace the affected subsystem.
- [x] architect for the shape.
- [x] Blocking first steps. Gates run before fan-out. 已确认方案和 dev 分支。
- [x] Independent workstreams. 实现由一名负责人独占后端仓，审查分开。
- [x] Shared mutable state. 后端共用 Wire 和路由，串行修改。
- [x] Smallest safe decomposition. 单一负责人维护同一调用链。
- [x] Delegate code-writing to a subagent using your configured feature model.
- [x] Verify on the matching surface. 本地真实服务与 test 库完成；目标小程序联调待部署。
- [x] Rebase into small, ordered commits. skip: 用户未要求提交，项目开发阶段默认不提交。
- [x] If the design is contested, interrogate before shipping. skip: 已确认方案。
- [x] Run Opening a PR. skip: 用户未要求 PR。
