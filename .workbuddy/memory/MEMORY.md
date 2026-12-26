# 项目长期记忆（bean-workbench）

## 工程结构
- 多子模块工程。业务仓：`backend-superone`（Go+Gin+GORM）、`uni-superone`（微信绿「豆流便签」）、`frontend-contracts`（契约源：openapi yaml + types + apis，git submodule 挂 `uni-superone/src/contracts`）、`uni-gknow`（鹅懂个啥，含「大鹅快划」2D 主包页 + `game3d/` 独立 3D 分包）。
- 测试库硬编码共享远程库；DDL/写操作须用户「继续」逐项授权；迁移 `go run ./scripts/migration -action=exec-sql -sql-file=<path> -env=test`。
- 分支：dev 开发、就绪合 release；**开发阶段不擅自 commit，保持未提交工作区**；子仓改动须 push 远端后才 bump 父仓子模块指针。

## 环境
- macOS arm64。助手 Bash PATH 不完整：`go` 用 `~/sdk/go/bin/go`，`brew` 用 `/opt/homebrew/bin/brew`；判「没装」前先排除 PATH。
- `make check` 跑 `script/check-workbench.py`（必需文件 + skill 命名一致 + md 相对链接）。backend-superone 仍是 Windows 脚本，非明确需求不动。

## skill
- 实体在 `.agents/skills/`，`~/.agents` 是外链；改动全局生效，台内试用先 `git stash push -- .agents`。
- 编号 `{前缀}-{阶段号}{序号}-{后缀}`；`dev-flow` 单入口编排 00→01→02→03→04，细则按需读 references，独立能力放 `dev-flow-tools-*`；`wb-*` 是唯一不跑流水线的例外（router/skill-refactor/handoff）；`bn-*` 内容决策层已归档，工具层在用 `bn-tools-edit-flow`（按需辅助编辑、写作规则维护）、`bn-tools-format-flow`（排版与检查）、`bn-tools-publish-flow`（上传、草稿、按授权发布与回执），内容取舍由用户决定。
- 写法：正面表述、只给框架与步骤、不把单次顺手行为固化成规则。

## 代码复杂度（豆哥定）
- 一套设计只解决一个问题，不叠加第二套解法；「留缝」默认不留（直接调用 > 端口+接线）；提新抽象前先确认删掉老方案仍成立；顺手清未使用字段/单调用者中间方法。
- **backup 是线上跑着的代码，默认按「它是对的」处理**（2026-10-02 纠）。说「既有实现有 bug」前必须把原文核到具体行、确认依赖链真断了；推断出的 bug 基本是漏看隐式前提（如 `reactive()` 深代理）。判断错了要在 process 文档与记忆里明确更正。

## 目录与文档约定
- **走 dev-flow 的需求，方案文档一律落 `task/projects/{任务编号}_{主题}/README.md`**（不是 `task/` 根；`task/projects/README.md` 只做索引，`task/registry.md` 是完整登记表）。建目录前先核对两个索引并按 `AGENTS.md` 分配编号。不往业务仓 docs/ 新增。活跃文档改名须同步 `AGENTS.md`/SKILL.md/引用并跑 `make check`。
- `handoff/` 一屏快照（最新一份）；`process/` topic 维度思考过程（做了什么/结论/被推翻判断/待核），纵向只增不改。

## carbon / 边界
- 暖色品牌（米白 #f5f0ea + 琥珀 #f0a050），无红绿独立色；两人留痕空间，禁已读未读/强提醒/催回复/任务式推进。

## uni-superone 前端（豆流便签）
- 微信绿 #07C160；令牌 `--so-*`，主题类 `.theme-light`/`.theme-dark`。视觉以 carbon 首页为样板（rail+swiper+底部操作栏+主按钮遥控+反受控弹层+高度链），不自创。
- **首页高度链**（塌陷两次，改这块必查）：`.so-index` 必须 `display:flex; flex-direction:column`，否则 `.so-index__workspace` 的 `flex:1` 静默失效 → swiper 撑不开 → 面板裁成空白（不报错）。链：so-index(flex column,100vh-nav)→workspace(flex1)→main(flex1)→swiper(flex1)→swiper-item(100%)→面板 scroll-view(px)。**flex:1 的父级必须真是 flex 容器**。
- **真机坑**：① 令牌只挂 `page` 与主题类，**禁 `:root`**；② `page` 不设主题背景，交给页面根容器；③ 用 `background: var(...)`，不写硬编码兜底；④ 不支持 `<component :is>`；⑤ 弃用 `uni.getSystemInfoSync()`，用 getWindowInfo/getAppBaseInfo/getDeviceInfo。
- 页面包 `<so-page>` 门禁（profile 除外）；原生全局对象声明在 `src/types/platform.d.ts`（裸 `wx` 在此补，别另建 d.ts）。设计见 `task/projects/archive/dev-flow/QA21_superone-modules/`。
- **契约子仓**：`uni-superone/src/contracts` 是自己的子模块（release），父仓 `git submodule status` 看不到。更新：`cd business-repo/uni-superone/src/contracts && git fetch origin release && git merge --ff-only origin/release`，改完 uni-superone 多一个「M src/contracts」。**查契约前先确认这个指针**。
- **子日志四条接口边界**（2026-10-02）：① 列表只返「纯根」或「纯某父的子」，total 只数当前层级；② `TopicLogListItem` 无 child_count → 详情页不显示跟进数；③ `UpdateTopicLogReq` 无 parentLogId → 层级创建后固定不能挪；④ `DeleteTopicLog` 不级联 → 删根留孤儿子记录，删除功能没做。后端支持任意层级，UI 只做两层。
- **登录只在响应返回未登录码时触发**（2026-10-02 定）：`utils/request.ts` 的 `handleLoginExpired` 命中 `LOGIN_EXPIRED_CODE(-100004)` 才 `reloginOnce()` 换 token 重放（并发去重）。**任何地方都不要主动调 `getLoginAdapter().login()`**。
- **topic 模块（首个功能，2026-10-02）**：首页 PANELS 首位，面板 `biz-topic-panel`（行式+分隔线、无搜索、三态+refresher+canLoadMore 防抖）+ 详情页 `pages/topic-detail/index`（hero 属性区 + `so-timeline` 按天分组、竖线伪元素、圆点只有 mark 位掩码命中才上语义色）。三态组件 `so-empty-state`/`so-loading-state`（照 carbon 结构、样式重写，carbon 那两个 CSS 有 bug）。时间收在 `utils/time.ts`（**后端时间戳秒级**）；`getNavigationBarHeight()` 在 `utils/layout.ts`。**看 topic 必须先切真实态**（so-page 门禁下非真实态走演示页/「开发中」）。
- **topic 契约**：`topic/list` 只给 id/名称/描述/时间/top；`topic/detail` 同 item；`topic/log/list` 支持 `topicIds[]` 批量（最近一条预览靠它，条数不精确别显示）。`top` 是**时间戳非布尔**，`mark` 是**位掩码**；排序统一在读取出口（top DESC + createTime DESC）。
- **markdown 两条路别混**：① 展示走 AST 不碰 HTML——`utils/markdown.ts` 用 `marked.lexer` 摊平 `MdBlock[]` → `so-markdown`/`so-md-inline`（存储展示全 Markdown，`html` token 当纯文本）；② 编辑器走 backup 原生 `<editor>` 的 HTML 往返——`utils/md-html.ts` 的 `markdownToHtml`/`htmlToMarkdown`（编辑区内 HTML，出区立刻 Markdown，不交叉）。
- **编辑器照搬 backup**（2026-10-02 豆哥三次否掉另起炉灶后拍板）：`so-md-editor.vue`+`so-md-editor-toolbar.vue`+`utils/md-html.ts` 整份复制后改主题改 bug。**要改既有实现，先整份搬来跑通再谈优化。** 图标字体与皮肤在 `styles/07-vendors/`，已接入 `index.scss`。
- **编辑器三个已修坑**：① `uploadImage()` 返回 `WxUploadResp` 对象，地址在 `.url`，非字符串；② 敲完字 100ms 内点完成/失焦丢字 → 完成/失焦前先 flush（`commitInput`/`flushInput`）；③ 工具栏 `activeEditor` 依赖显式响应式——本项目 pinia 无 backup 的 `reactive(globalData)`，`editor-manager` 导出 `activeEditorId` **ref**。
- **编辑器管理器模块级单例** `utils/editor-manager.ts`（替代 `app.globalData.editorManager`）。工具栏不接 props，状态从当前激活实例读，按钮直接调实例同名方法；无全局浮动工具栏，一律内嵌编辑器下方。
- **原生 editor 能力边界**：标签无 pre/code/blockquote → 代码块退化纯文本、引用退化段落、表格退化文本、分割线退化空行（编辑旧记录再存会丢这些结构）。EditorContext 无 focus 方法。待办 `format('list','check')` 支持但豆哥不要。
- **markdown 排版**：段落/引用/列表内容**不要 `display:flex`**（flex 把 `<text>` 片段变独立盒子，长句整段跳行）；`word-break:break-all` 挂 `.so-md` 根部靠继承。
- **跨仓照抄样式：令牌按数值换算不按名字对号**（2026-10-02 教训）。backup `--radius-sm/md/lg/xl`=6/8/12/16rpx，我们 `--so-radius-sm/md/lg/xl`=12/20/28/40rpx。backup 的 md/lg/xl → `--so-radius-sm`(12rpx)；backup `--spacing-lg`(20rpx)→`--so-space-md`(24rpx)，`--spacing-md`(16rpx)→`--so-space-sm`(16rpx)。
- **功能页不套落地页视觉**（2026-10-02 纠「太夸张」）。superone 调性干净克制、**靠细边框+轻阴影分层、不靠重色块**，对标微信/滴答清单工具页。分区标题 28rpx medium + text-secondary；状态标签并入元信息行。**抄 carbon 只抄布局分区思路。**
- **卡片层级：页面 `--so-bg-secondary`、卡片 `.so-card` 默认（elevated）**，即「灰底白卡」。**不要反着做「白底灰卡」**（2026-10-02「好丑好割裂」）。协调靠同层级卡片去投影 + 块间距收紧（16rpx），不是反转明暗。
- **卡片必须成组**（2026-10-02 纠）：页内 ≥2 张同层卡（主题详情页=头部卡+输入卡+记录卡）；去到只剩一张就过头。卡内边距普通 24rpx，**包自带边框编辑器的卡用 16rpx**。覆盖卡片外观只在 06-pages 写 `.p-topic-detail .so-card`，不动 `.so-card` 本身。

## uni-gknow / 大鹅快划
- 「点选水道错位」先确认页面：主包 2D 是 5 个等分 `dash__lane` view 接 `@tap`；`game3d/` 3D 是 canvas 触摸 + 相机反算。两套互不相干。
- **3D 点选三处必须同源**：`boundingClientRect` 实测尺寸 → `resize()` 相机视口 → 点击比例。任一处硬编码整屏宽会压缩比例（右侧水道依次左偏）。同一 `NodesRef` 上 node 的 `fields` 回调不得覆盖 rect 实测尺寸。
- 微信 canvas 触摸 `x/y` 是 canvas 局部坐标；普通 Touch `clientX/clientY` 是视口坐标，减实测 `left/top`。不混算、不写死 CSS 百分比偏移。
- **透视版（2026-11-17 第 20 轮起）**：`PerspectiveCamera` 眼位 (0,15,17) 看原点，`fitFov(aspect)` 按包围盒 x±3.9/y-0.4..1.9/z±8.6、limit 0.98 二分求最小 fov。点选传 **x/y 两个局部比例**，相机基向量反投影射线与水面 y=-0.19 求交，按 worldX 定道；只看横坐标必错。包围盒放大会把 fov 推到 80°+、竖屏水道缩到屏高 1/3，岸边景物允许自然裁切。验证：8 aspect × 5 道 × 33 深度 × 5 横向偏移，误判 0。
- 上传体验版：`cli upload --project <uni-gknow>/dist/build/mp-weixin -v <版本> -d <备注> --port 24589`，**不能带 `-i`**（code 17）；`-v` 与 manifest `versionName` 不联动。

## beannote（豆小匠）
- 行为规范只在 skill，文档只描述项目本身。`topics/` 一篇一目录 + `manifest.yaml` 状态源；槽位 `01_选题卡`…`06_复盘`。投资认知：反口号说教，讲测量方法+背后道理，给阈值不堆公式。

## 测试服务器 8.155.38.83（backend-superone 部署机）
- 免密 `ssh root@8.155.38.83`（id_ed25519），hostname `milk2025`，Ubuntu 22.04。
- **规格极小**：2 vCPU、内存 1673 MB、磁盘 40G、**直读 27.7 MB/s**；原 swap 0（swappiness=0），**已加 2G swap**；supervisor 8 服务 + docker 5 容器（mysql 单容器 418MB 占 25%）。
- **构建失败真因不是 CPU 不够**（静置 100% idle）：磁盘慢 + 无 swap 抖动 + `deploy.sh` 的 `run_with_timeout 300` 太短。温缓存 `go build` >10 分钟。
- **⚠️ 全量重编会打崩机器**（2026-10-02 亲测，无 swap 时）：改 `CGO_ENABLED` 等改变缓存键 → 全量重编 → 内存耗尽 → 挂死重启（journal 断写 9 分钟，无 OOM 记录因为抖到写不出日志）。**加 2G swap 后不再复现**。
- **加 swap 后耗时**：冷构建 222s、缓存失效首次 126s、**增量 11s**。产物 54.96MB→38.27MB。`deploy.sh` 超时定 **600s**。提速最大头 **`CGO_ENABLED=0`**（去掉 gcc 外部链接），不需要 `-p 1`。
- **Dockerfile 没在跑**：`superone:latest` 镜像 18 个月前、无容器用；superone 由 supervisor 起宿主机二进制。`make build` docker 路休眠。
- **重启后 superone 不自恢复**：supervisord 开机拉所有程序，MySQL 没就绪 → `dial tcp 127.0.0.1:3306: connect: connection refused`，重试耗尽转 FATAL。已装自愈 `/usr/local/bin/so-recover.sh`（等 supervisorctl → 等 3306 最多 7.5 分钟 + 20s → 重启 5 个依赖 DB 服务 → 复核，仍有 FATAL 再拉一次），crontab `@reboot` 触发，日志 `/var/log/so-recover.log`。
- **每日 3:06 自动重启**（豆哥要求）：crontab `6 3 * * * /usr/sbin/reboot`（时区 Asia/Shanghai）。**能安全运行全靠上面 @reboot 自愈，两者必须成对存在**。
- 部署两路径：`make build`→docker build；`deploy.sh test`→宿主机 `go build` + `supervisorctl reload`（失败发企微告警）。`deploy.sh` 已无 `go mod tidy`。
- **新增依赖不用上服务器 `go mod download`**（实测）：Go 1.16+ 默认 `-mod=readonly`，`go build` 自动下载 go.mod 已声明模块但不补写；本地 `go get` 后连同 go.mod/go.sum 一起提交即可。漏提交明确报错，不会静默带病上线。
- **远程排障坑**：① `pkill -f "<pattern>"` 匹配承载命令的 shell 自身导致 SSH 断连（exit 255），先取 PID 再 kill；② 内存打爆时 TCP 能连、ping 通但 sshd 不发 banner（`Connection timed out during banner exchange`），应等待内存释放，恢复后用 `uptime` 判断是否重启过。
- 装 Go 不用下 tarball：模块缓存 `golang.org/toolchain@v0.0.1-goX.Y.Z.linux-amd64` 就是完整 SDK，`cp -r` 到 `/usr/local/go` 后 `chmod -R u+w`（toolchain 文件默认只读）。
- 本机配置放 `.agents/local-config/`（Git 忽略），按能力子目录。公众号凭证 `wechat/credentials`、缓存 `wechat/token-cache/`；排版发布已内化，原 WorkBuddy 两个公众号 skill 已移除。
