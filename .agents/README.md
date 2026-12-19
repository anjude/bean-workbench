# 跨项目 Agent skill 源

这里存放跨项目复用的 skill。实体在 bean-workbench 仓库里，由工作台 git 做版本管理；`~/.agents` 是指向这里的外链，其他 Agent 工具和其他项目通过它读到同一套 skill。

## 目录结构

```text
.agents/                  本目录，工作台仓库内的实体
├── README.md             本文件，接入说明
├── skills/               skill 实体，按族群规则命名（wb-* 和平台适配能力使用语义名）
│   ├── dev-flow          开发流程唯一入口，细则在 references/
│   ├── tools-*           新增的独立工具能力，如图片上传、SRT 白板动画
│   ├── dev-flow-tools-*  仓库、数据库与 SVG 独立能力
│   ├── bn-tools-*        文章辅助编辑、排版与发布三个工具
│   ├── xhs-tools-*       小红书公开内容研究与预发布准备工具
│   ├── lemo-opuscar      Lemo-Opuscar 视频制作平台适配 Skill
│   ├── superone-mcp-*    Superone MCP 客户端接入与业务操作能力
│   ├── finance-tools-*   理财分析、分层日报与仓位目标记账
│   └── wb-*              工作台基建（5 个，不编号）
└── vendor/product-video/ 第三方视频制作能力的固定版本
```

`skills/lemo-opuscar/` 负责一般影片制作；`skills/tools-whiteboard-illustration/` 提供白板风格静态插图与共用视觉规范，`skills/tools-srt-whiteboard-animation/` 保留字幕驱动的白板动画专用流程。Lemo 上游风格库与渲染依赖在首次制作时按需拉取。`vendor/product-video/` 仅为归档样片保留的历史依赖，来源与许可见 [vendor/README.md](vendor/README.md)，不再作为活跃 Skill 调用。

## 其他项目怎么读到

多数 Agent 工具会直接读 home 目录下的 `.agents`，所以外链在，其他项目什么都不用做：

```bash
ln -s /Users/bean/workspace/bean-workbench/.agents ~/.agents
```

某个项目想在本仓目录里也能看到，再建一条项目内链接：

```bash
ln -s ~/.agents /path/to/your-project/.agents
```

摘除时用 `rm /path/to/your-project/.agents`，**不要带尾斜杠**，否则会顺着链接删到这里的实体。

换机器或移动工作台目录后，外链会失效，重建一条即可。

## 小红书内容研究

小红书内容学习与预发布准备由 `skills/xhs-tools-content-research/` 提供。采集、素材下载和发布工具保留各自边界，不将第三方代码、账号凭证或采集数据混入 skill；详见该 skill 的工具说明。

## 版本控制

skill 文件就是工作台仓库的普通文件，跟着工作台一起提交，不需要单独操作：

```bash
cd /Users/bean/workspace/bean-workbench && make commit 说明改了什么
```

改动全局生效：所有读 `~/.agents` 的项目和工具都会看到最新版。只想在工作台内试的改动，用 `git stash push -- .agents` 暂存。

## 编号体系

编号规则、阶段划分和完整编号表见 `~/workspace/bean-workbench/AGENTS.md`。新增 skill 前先读那份文档，不要凭感觉起名。

## 本地配置

`.agents/local-config/` 是工作台统一的本机配置入口，由 `.gitignore` 中的 `local-config/` 规则排除。按能力建子目录，存放不能提交的凭证、机器配置与私有缓存。目录权限 700，敏感文件权限 600；说明和脱敏模板应放在受版本管理的 skill references 或工作台文档中，不把实际值写入记录。

公众号使用 `local-config/wechat/credentials`（AppID、AppSecret 两行）与 `local-config/wechat/token-cache/`。脚本按自身位置定位工作台配置目录，不依赖执行时的当前目录。仍支持环境变量与显式凭证文件覆盖。换机器需要单独配置这些本地文件，Git 不负责分发凭证。

通用图片上传使用 `local-config/image-upload/admin.jwt`；具体环境、调用方法和适用范围见 [图片上传 skill](skills/tools-image-upload/SKILL.md)。

backend-superone 的 test/live API 鉴权由 [backend auth skill](skills/tools-backend-auth/SKILL.md) 从业务仓配置即时读取并签发短时 JWT；不保存 JWT，也不把环境密钥复制到工作台配置或过程记录。
