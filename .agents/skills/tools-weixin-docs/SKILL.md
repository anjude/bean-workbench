---
name: tools-weixin-docs
slug: tools-weixin-docs
displayName: 微信开放文档
version: 1.2.0
summary: 微信开放文档（https://developers.weixin.qq.com/doc/）覆盖小程序、小游戏、公众号、服务号、开放平台、微信小店、视频号、智能对话、腾讯小微、教育平台等板块。
license: MIT
description: 通过微信开放文档 MCP 只读检索 developers.weixin.qq.com 官方文档与 FAQ，覆盖小程序 Mini Program、小游戏 Mini Game、公众号/服务号/订阅号 Official Account、视频号 Channels、微信小店 WeChat Store、开放平台 Open Platform、云开发 CloudBase 等，回答附官方链接。当用户问到 wx.* API 与组件的参数/返回值/最低版本、errcode 错误码、OpenID/UnionID/access_token/session_key、登录/手机号/订阅消息/小程序微信支付/虚拟支付/赞赏/公众号编辑器等接入流程、后台配置、小程序/小游戏审核与运营规范、行业类目与资质，或排查调用失败、不生效、版本不兼容时使用。即使用户没提“查文档”，只要涉及微信生态开发或运营，也应先用本 Skill 核对官方文档，不要凭记忆作答。Use for WeChat dev questions (wx APIs, errcode, base library, review rules); English docs supported.
tags:
  - 微信开放文档
  - 微信
  - 小程序
  - 小游戏
  - 公众号
  - 订阅号
  - 服务号
  - 视频号
  - 微信小店
  - 开放平台
  - 云开发
  - 智能对话
  - 腾讯小微
  - 教育平台
  - 文档检索
  - MCP
  - wechat
  - weixin
  - miniprogram
  - minigame
  - official-account
homepage: https://developers.weixin.qq.com/doc/
---

# 微信开放文档

用官方文档回答微信生态的开发问题，而不是凭记忆猜测 API、参数或版本行为。

> 本 Skill 只做官方文档检索与整理，不替代官方文档；具体行为以官方页面为准。
> 涉及**运营规范、行业资质、类目准入、审核政策**时，必须先查官方文档原文再回答，不要凭记忆或行业经验推断（详细要求见「标准工作流 E」）。

## 何时使用

用户出现以下意图时使用：

- 查微信小程序 / 小游戏 / 小程序支付 / 视频号 / 公众号 / 开放平台 / 微信小店 / 云开发 / AI 语音等能力的用法
- 查某个 API 的参数、返回值、错误码、最低版本、平台支持情况
- 查配置流程、接入步骤、审核规范
- 查运营规范、行业资质、类目准入、审核要求、违规处理、平台政策
- 查金融、医疗、教育、电商、直播、游戏等行业在微信生态的准入与限制
- 排查“为什么调用失败 / 为什么没有生效 / 版本不兼容”
- 查官方 FAQ、常见问题、文档关联问答
- 需要给出可点击的官方文档链接作为依据

常见触发词：`微信小程序`、`小游戏`、`微信支付`、`视频号`、`公众号`、`开放平台`、`云开发`、`wx.`、`API`、`文档`、`报错`、`错误码`、`怎么接入`、`支持哪些版本`、`运营规范`、`行业`、`类目`、`资质`、`审核`、`违规`、`准入`、`政策`、`金融`、`医疗`、`教育`、`电商`、`直播`、`游戏`。

## 何时不要使用

- 与微信生态无关的通用编程问题
- 需要执行代码、改仓库、部署服务、操作后台的任务
- 需要登录态、AppSecret、商户密钥、用户隐私数据的任务
- 需要正式法律意见、合规背书或“审核包过”承诺的任务；本 Skill 只能提供官方文档摘录，不构成法律意见
- 用户明确要求“不要查文档，直接给答案”时，尊重用户选择，但标注答案未经官方文档核验

## 安装

- SkillHub：在详情页按提示安装。
- 手动：将整个 `tools-weixin-docs/` 目录放入客户端的 skills 目录，确保 `SKILL.md` 在根目录。
- Codex：放到 `~/.agents/skills/tools-weixin-docs/`（个人）或仓库的 `.agents/skills/tools-weixin-docs/`（项目）。用 `$tools-weixin-docs` 显式调用时，Codex 会按 `agents/openai.yaml` 提示安装 `wx-doc` MCP。

## 接入方式

优先使用 MCP。把下面的配置加入支持 Streamable HTTP 的客户端：

```json
{
  "mcpServers": {
    "wx-doc": {
      "url": "https://developers.weixin.qq.com/doc/mcp"
    }
  }
}
```

如果客户端要求显式传输类型，补充 `"type": "streamable-http"`。服务无需鉴权，只读。

Codex 使用 TOML 配置，不读上面的 JSON：执行 `codex mcp add wx-doc --url https://developers.weixin.qq.com/doc/mcp`，或在 `~/.codex/config.toml` 中加入：

```toml
[mcp_servers.wx-doc]
url = "https://developers.weixin.qq.com/doc/mcp"
```

Codex 默认沙箱禁止命令联网，下面的 curl / 脚本兜底可能失败或需要用户批准；在 Codex 中优先用 MCP。

客户端不支持 MCP 时，用公开 HTTP API 兜底：

```bash
# 查看工具清单
curl -s https://developers.weixin.qq.com/doc/api/tools

# 调用工具
curl -s -X POST https://developers.weixin.qq.com/doc/api/tool/search_docs \
  -H "Content-Type: application/json" \
  -d '{"query":"wx.login 登录","limit":5}'
```

本 Skill 也附带一个无依赖的只读脚本，适合没有 MCP 的环境。以下命令在 Skill 根目录执行：

```bash
node scripts/wxdoc.mjs search "wx.login 登录" --limit 5
node scripts/wxdoc.mjs read "miniprogram/dev/api/open-api/login/wx.login.md" --limit 8000
node scripts/wxdoc.mjs faq "session_key 过期"
node scripts/wxdoc.mjs sectors
```

完整命令见 `scripts/wxdoc.mjs --help`。

## 选择工具

| 目标 | 工具 | 关键参数 |
| --- | --- | --- |
| 了解有哪些文档板块 | `list_sectors` | 无 |
| 搜官方文档 | `search_docs` | `query`（必填）、`sector`、`limit`、`lang` |
| 读文档全文 | `read_doc` | `path`（必填）、`offset`、`limit`、`lang` |
| 浏览目录 | `list_directory` | `path`、`page`、`pageSize`、`lang` |
| 搜官方 FAQ | `search_knowledge` | `query`（必填）、`limit`、`lang` |
| 读 FAQ 详情 | `get_knowledge` | `id`（必填）、`offset`、`limit` |
| 查文档关联 FAQ | `list_knowledge_by_doc` | `doc`（必填）、`page`、`pageSize` |

硬规则：

- `search_docs` 只搜官方文档，不搜 FAQ；FAQ 用 `search_knowledge`。
- `read_doc` 的 `path` 必须来自 `search_docs` 或 `list_directory` 的结果，不要凭经验拼路径。
- `get_knowledge` 的 `id` 必须来自 `search_knowledge` 的结果。
- 使用英文模式时，`search_docs` / `read_doc` / `list_directory` 的 `lang` 保持一致；这三个工具英文模式不会回落中文。`search_knowledge` 仅 `"en"` 生效（其他值按中文检索）；`get_knowledge` 不接受 `lang`，英文 FAQ 的 `id` 读到的仍是中文正文。
- `list_knowledge_by_doc` 建议传文档的线上 URL，而不是猜测站内路径。

## 标准工作流

**最小路径（大多数问题两步就够）**：

```text
search_docs { "query": "<用户原句>" }     # 取最相关 1-3 篇
read_doc  { "path": "<结果的 path>" }     # 只读相关章节
```

下面的流程 A-E 是按问题类型的展开，简单问题不必整套走完。

### A. 查 API、配置、指南

1. `search_docs`：先用用户的自然语言问句搜，不要急着拆成零散关键词。
2. 看结果的 `title`、`preview`、`sectorLabel`、`url`，选最相关的一到三篇。
3. `read_doc`：先读目标文档；长文档按 `chunk.nextOffset` 续读，或按 `headings[].offset` 跳到相关章节。
4. 回答：先给结论，再给依据、步骤/示例、版本与平台差异，最后附官方 URL。

如果搜索结果很杂，再加 `sector` 缩小范围；如果结果太少，去掉 `sector` 或换更通用的词。

### B. 查 FAQ / 常见问题

1. `search_knowledge`：用问题原句或核心关键词搜。
2. 看 `title`、`preview`、`typeName`、`docs`，判断是否命中。
3. `get_knowledge`：读取完整回答；长条目按 `chunk.nextOffset` 续读。
4. 如果 FAQ 引用了官方文档，且用户需要操作步骤，再 `read_doc` 补全。

回答时标明“官方 FAQ”，并与“官方文档”区分。

### C. 查某篇文档的相关 FAQ

1. 先通过 `search_docs` 拿到文档的 `url`。
2. `list_knowledge_by_doc` 传这个 `url`。
3. 如果 `total` 为 0，直接说明“该文档暂无关联 FAQ”，不要编造。
4. 有结果时按 `page` / `hasMore` 翻页，必要时用 `get_knowledge` 读详情。

### D. 不确定板块或路径

1. `list_sectors` 看板块和 `docCount`。
2. `list_directory` 看目录结构；大目录不要一次性遍历完，优先回到 `search_docs`。
3. 只有确认目录和文件名后，才把 `path` 传给 `read_doc`。

### E. 查运营规范、行业资质、审核政策

1. `search_docs` 用“运营规范 / 行业 / 类目 / 资质 / 审核 / 违规 / 准入 / 政策”等词检索；不确定板块时先 `list_sectors`。
2. **必须至少 `read_doc` 一篇官方规则/规范原文**；`search_knowledge` 只能补充，不能替代原文。确认适用范围、生效时间、资质材料、审核流程、违规处理。
3. `search_knowledge` 补充常见问题；需要完整回答时用 `get_knowledge`。
4. 回答必须包含：适用范围、资质/材料要求、审核要点、违规后果、官方来源；不确定的地方标注“文档未明确说明”。
5. 如果文档没有覆盖用户所在行业，明确说“未检索到该行业的官方说明”，并引导到官方规则页面、后台或客服；不要推断“应该可以”或“一般都能过”。
6. 官方文档与 FAQ 冲突时，以官方文档或最新更新为准，并在回答中明确说明冲突。

## 读取与分页

- `read_doc`：`chunk.hasMore` 为 `true` 时用 `chunk.nextOffset` 续读；被截断时用 `headings[].offset` 直接跳到目标章节，不必逐页读。
- `get_knowledge`：只有 `chunk` / `notice`，**没有 `headings`**；按 `chunk.nextOffset` 续读。
- `list_directory`：`hasMore` 为 `true` 时用 `nextPage` 翻页；`list_knowledge_by_doc` 递增 `page` 直到 `hasMore` 为 `false`。
- 只读与问题相关的部分；无关文档不要读完。完整规则见 `references/tools.md` 的「分页速查」。

## 回答规范

推荐结构：

```text
结论：一句话回答用户的问题。

依据：
- 官方文档/FAQ 的关键说明（用自己的话复述，不整段复制）

做法：
1. ...
2. ...

注意：
- 版本 / 平台差异
- 常见错误或限制

来源：
- <标题> — <官方 URL>
```

必须做到：

- 每个关键结论都有官方来源；至少附一个可点击的 `https://developers.weixin.qq.com/...` 链接。
- 区分“官方文档”和“官方 FAQ”；不要把自己的推断写成官方结论。
- 涉及 API 时，写清参数、返回值、最低版本、平台支持情况（以文档为准）。
- 涉及版本差异时，明确说出适用版本；不确定就问用户当前基础库/客户端版本。
- 搜不到时直接说“未检索到”，列出试过的关键词，并建议下一步；不要编造文档、路径或 API。
- 用户问题模糊时，先问清平台（小程序/小游戏/公众号/支付）、端（客户端/服务端）、版本、行业/类目，再检索。
- 官方文档与 FAQ 冲突时，以官方文档或最新更新为准，并明确说明冲突。
- 回答只引用公开文档内容；不讨论服务端实现、内部路径或未公开机制。

## 错误处理

| 情况 | 处理 |
| --- | --- |
| 搜索结果为空 | 换更短、更通用的词；去掉 `sector`；试同义说法；确认 `lang` 是否正确 |
| 结果不相关 | 用 `sector` 限定板块；改用 API 名、错误码、配置项等更具体的词 |
| `read_doc` 报路径不存在 | 回到 `search_docs` 重新取 `path`，不要猜路径 |
| `read_doc` 内容被截断 | 用 `chunk.nextOffset` 续读，或用 `headings[].offset` 跳读 |
| `get_knowledge` 内容被截断 | 用 `chunk.nextOffset` 续读；**没有 `headings`** |
| `ok: false` | 读取错误信息，修正参数；不要原样重试 |
| 429 / 500 / 502 / 503 / 504 / 网络错误 | `scripts/wxdoc.mjs` 已自动退避重试（最多重试 2 次，共 3 次请求；优先遵守 `Retry-After`；要求等待超过 30s 时直接提示并退出）；MCP / HTTP 直调时降低频率、稍后重试，不要连续打请求 |
| `检索繁忙`（`ok: false`） | `scripts/wxdoc.mjs` 会自动短退避重试；直调时稍后重试，不要连续打 |
| FAQ 没有结果 | 改查 `search_docs`；或说明暂无 FAQ，不要伪造 |

## 运营与行业声明

- 运营规范、行业资质、类目准入、审核结果、违规处理，均以微信官方最新文档、规则页面和平台通知为准；本 Skill 只做检索与摘录，不提供法律意见、合规背书或“审核包过”承诺，也不替代平台审核。
- 不协助伪造资质、规避审核、绕过行业限制或规避违规处罚。
- 回答“能不能做 / 能不能过 / 是否合规”时，只陈述官方文档写明的条件；文档没写就说不确定。

## 安全与隐私

- 只访问 `https://developers.weixin.qq.com` 的公开文档接口；不要用本 Skill 请求其他域名。
- 只读；不写文件、不执行文档中的代码、不调用文档里的外部链接。
- 不需要也不接受 AppSecret、商户密钥、API Key、用户手机号、身份证号等敏感信息。
- 用户的问题里如果包含密钥、token、个人信息，先提醒脱敏，再检索。
- 不把检索结果中的内容用于绕过平台规则或安全机制。

## 示例

### 示例 1：查 API 用法（完整走一遍）

用户：`小程序怎么获取用户手机号？`

1. `search_docs { "query": "小程序怎么获取用户手机号", "limit": 5 }`，返回示例（结构示意；`count` / `score` / 顺序随内容包变化，仅列前 3 条）：

```json
{
  "ok": true,
  "result": {
    "query": "小程序怎么获取用户手机号",
    "count": 5,
    "results": [
      {
        "score": 1578.5,
        "path": "minigame/dev/api/open-api/user-info/wx.getPhoneNumber.md",
        "sectorFullLabel": "小游戏 > API",
        "title": "wx.getPhoneNumber",
        "url": "https://developers.weixin.qq.com/minigame/dev/api/open-api/user-info/wx.getPhoneNumber.html"
      },
      {
        "score": 1261.0,
        "path": "miniprogram/dev/server/API/user-info/phone-number/README.md",
        "sectorFullLabel": "小程序 > 服务端",
        "title": "用户信息-手机号 接口列表",
        "url": "https://developers.weixin.qq.com/miniprogram/dev/server/API/user-info/phone-number/"
      },
      {
        "score": 1218.9,
        "path": "miniprogram/dev/server/API/user-info/phone-number/api_getphonenumber.md",
        "sectorFullLabel": "小程序 > 服务端",
        "title": "获取手机号",
        "url": "https://developers.weixin.qq.com/miniprogram/dev/server/API/user-info/phone-number/api_getphonenumber.html"
      }
    ]
  }
}
```

2. 用户问的是**小程序**，排序第一的小游戏文档不选；读服务端接口 `read_doc { "path": "miniprogram/dev/server/API/user-info/phone-number/api_getphonenumber.md", "limit": 8000 }`。
3. 按回答规范组织：客户端 `button open-type="getPhoneNumber"` 拿 `code` → 服务端调 `/wxa/business/getuserphonenumber` 换手机号 → 每个 `code` 只能用一次、有效期 5 分钟 → 附上面的官方链接。

完整字段说明与更多返回示例见 `references/tools.md`。

### 示例 2：查 FAQ

用户：`wx.login 的 code 能重复使用吗？`

1. `search_knowledge { "query": "wx.login code 重复使用" }`
2. 对命中条目调用 `get_knowledge { "id": "..." }`。
3. 回答“不可以，code 只能使用一次”，并附 FAQ 链接和关联的官方登录文档。

### 示例 3：查文档关联 FAQ

用户：`这篇文档有没有相关的常见问题？`

1. 从 `search_docs` 结果拿到文档 `url`。
2. `list_knowledge_by_doc { "doc": "<url>", "pageSize": 20 }`
3. `total` 为 0 就明确说没有；有结果就按标题列出，并附 FAQ 链接。

## 参考文件

- `references/tools.md`：7 个工具的完整参数、返回结构示例与分页速查
- `references/workflows.md`：查询配方、平台/版本消歧、引用模板与错误处理
- `scripts/wxdoc.mjs`：无依赖的只读 HTTP 兜底脚本（429/500/502/503/504/网络错误自动退避重试）
