# live 备注同步 · 过程记录

- 任务目录：`task/daily/QBF1_gknow-content-maintenance/`
- 阶段：08 内容维护
- 时间：2026-12-03

## 做了什么

- 按用户授权检查 live 管理 API 身份与数据库只读连接；backend-superone 的本机配置具备 live 签名所需设置，但现有本地身份 JWT 仅能按 test 密钥验证，不能作为 live 身份。
- 检查 `.agents/local-config/backend-superone/`、相关本地凭证目录及项目运维文档，没有找到 live 管理身份文件或已批准的数据库 CA 引用。
- 尝试按现有迁移连接参数只读查询 `user_tab`。MySQL 客户端返回 `ERROR 2026 (HY000): TLS/SSL error: self-signed certificate in certificate chain`；没有关闭 TLS 校验、信任当前连接返回的证书或执行任何写操作。

## 得到的结论

- 后端 `user_tab.admin` 表示管理员，`openid` 是管理员 JWT 的身份字段；只有在可信 DB TLS 连接恢复后才能读取实际 admin 记录并签发 live JWT：`business-repo/backend-superone/internal/model/user_tab.go`、`business-repo/backend-superone/internal/middleware/jwt.go`、`.agents/skills/tools-backend-auth/scripts/with_auth.go`。
- 本次没有读取 live wheel 状态或选项，也没有发起成功的 live API 请求；test 结果仍按 `process/07-大转盘备注更新.md` 记录。live 更新尚未开始。

## 被推翻的判断

- 先前判断现有 live 配置足以立即签发请求凭证；实际 helper 还需有效身份，test JWT 无法由 live key 验签，DB 查 admin 又被 TLS 信任链阻断。

## 待核 / 没答上来

- 唯一阻塞：缺少数据库服务方或项目运维确认的 CA 证书文件。用户提供或将其放入工作台忽略的本地配置目录后，按该 CA 建立验证 TLS 的只读连接，查出 admin OpenID；随后先回查 live `where-to-go` 的 56 个 ID、版本和发布状态，再按既定范围只更新 `note` 并逐条回读。


## 2026-12-03 第 2 轮

### 做了什么

- 按用户指示改用 backend-superone 项目既有 Go DSN 只读查询；live `user_tab` 有多条管理员记录，按固定条件确认 canonical 管理员 `id=1 AND admin=1`，OpenID 未输出，保存到 `.agents/local-config/backend-superone/live-admin-openid`，权限 600，且文件被 Git 忽略。
- 回查 live `where-to-go`：版本 7、已发布、筛选优先、56 条深圳选项；与本地备份 ID 完全一致，写入前除 `note` 外无差异。
- 逐项使用 option upsert 和递增 `expected_version` 同步 56 条备注；完成后回读搜索结果、详情与 wheel 列表。
- 在内容维护 Skill 固定管理员筛选条件、OpenID 私有缓存路径和 helper 调用方式，后续直接复用。

### 得到的结论

- live 备注 56/56 与本地备份一致，版本 63，状态仍为已发布，`option_mode=1`；所有非 `note` 字段未变。其他两个转盘的版本、发布状态和选项数也未变；没有重新发布。
- 先前 CLI 的 TLS 错误来自不同连接器；本轮沿用用户指定的项目 Go DSN。

### 被推翻的判断

- 第 1 轮认为必须先取得数据库 CA 才能继续；项目已有 Go DSN，按该连接器只读查询成功，随后完成 live 更新。

### 待核 / 没答上来

- 无。
