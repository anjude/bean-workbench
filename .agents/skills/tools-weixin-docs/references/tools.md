# 工具参考

## 接入信息

| 项 | 值 |
| --- | --- |
| MCP 端点 | `https://developers.weixin.qq.com/doc/mcp` |
| MCP 传输 | Streamable HTTP |
| HTTP 工具清单 | `GET https://developers.weixin.qq.com/doc/api/tools` |
| HTTP 工具调用 | `POST https://developers.weixin.qq.com/doc/api/tool/<name>` |
| 请求头 | `Content-Type: application/json`、`Accept: application/json` |
| 鉴权 | 不需要 |
| 权限 | 只读 |

成功返回：

```json
{ "ok": true, "result": {} }
```

业务失败返回：

```json
{ "ok": false, "error": "错误说明" }
```

所有参数都是 JSON 对象；没有参数的工具有两种调用方式：MCP 工具不传参数，HTTP 调用传 `{}`。

**语言模式（`lang`）统一规则**：

- `search_docs` / `read_doc` / `list_directory`：不传时按中文；传 `"en"` 时检索英文文档；只接受合法语言码，非法值（如 `"zz"`）返回参数格式错误。
- `search_knowledge`：仅 `"en"` 生效；其他值（包括非法值 `"zz"`、其他合法语言码 `"ja"`）当前按中文检索，**不报错**。
- 中英文严格隔离，英文模式不做中文回落，英文内容缺失时可能返回空内容。
- 同一次查询里，搜索、读取、目录浏览的 `lang` 要保持一致。
- `get_knowledge` / `list_knowledge_by_doc` 不接受 `lang`；英文 FAQ 搜索出的 `id` 在 `get_knowledge` 里仍读取中文正文。

Windows 下建议直接使用 `scripts/wxdoc.mjs`，避免 cmd / PowerShell 的引号差异。

## 1. list_sectors

用途：列出全部文档板块及文档数量，用于了解可搜索范围，或给 `search_docs` 找 `sector`。

参数：无。

返回字段：

| 字段 | 说明 |
| --- | --- |
| `sectors` | 板块数组 |
| `sectors[].path` | 板块路径，可作为 `search_docs.sector` |
| `sectors[].label` | 板块短名 |
| `sectors[].fullLabel` | 完整层级名 |
| `sectors[].docCount` | 该板块文档数 |

示例：

```bash
curl -s -X POST https://developers.weixin.qq.com/doc/api/tool/list_sectors \
  -H "Content-Type: application/json" -d '{}'
```

使用建议：不确定该用哪个 `sector` 时先调它；`docCount` 很大的板块优先用 `search_docs` 定位，不要从目录硬翻。

## 2. search_docs

用途：搜索微信开放文档（小程序、小游戏、小程序支付、视频号等），返回文档路径、标题、摘要、相关度与线上 URL。

参数：

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `query` | string | 是 | 关键词或整句自然语言问题 |
| `sector` | string | 否 | 限定板块，取 `list_sectors` 的 `path` |
| `limit` | number | 否 | 返回条数上限，默认 20 |
| `lang` | string | 否 | 语言模式，见顶部「语言模式统一规则」 |

返回字段：

| 字段 | 说明 |
| --- | --- |
| `query` | 实际查询 |
| `terms` | 实际参与匹配的词 |
| `sector` | 板块过滤值，未传为 `null` |
| `count` | **本次返回**的条数（≤ `limit`，不是总命中数） |
| `results[].score` | 相关度得分 |
| `results[].path` | 文档路径，传给 `read_doc` |
| `results[].title` | 文档标题 |
| `results[].preview` | 摘要片段 |
| `results[].sector` / `sectorLabel` / `sectorFullLabel` | 板块信息 |
| `results[].url` | 官方线上链接，用于引用 |

示例：

```bash
curl -s -X POST https://developers.weixin.qq.com/doc/api/tool/search_docs \
  -H "Content-Type: application/json" \
  -d '{"query":"小程序怎么获取用户手机号","limit":5}'
```

返回示例（结构示意；`score` / `count` / 顺序会随内容包与 `limit` 变化，以本次调用为准；本次返回 5 条，下面仅列前 2 条）：

```json
{
  "ok": true,
  "result": {
    "query": "小程序怎么获取用户手机号",
    "terms": ["小程序", "怎么", "获取", "用户", "手机号"],
    "sector": null,
    "count": 5,
    "results": [
      {
        "score": 1578.499737072385,
        "path": "minigame/dev/api/open-api/user-info/wx.getPhoneNumber.md",
        "sector": "minigame/dev/api",
        "sectorLabel": "API",
        "sectorFullLabel": "小游戏 > API",
        "title": "wx.getPhoneNumber",
        "preview": "以 Promise 风格 调用：不支持 微信 鸿蒙 OS 版：支持 限制：仅在点击行为时调用……",
        "url": "https://developers.weixin.qq.com/minigame/dev/api/open-api/user-info/wx.getPhoneNumber.html"
      },
      {
        "score": 1261.0171902007437,
        "path": "miniprogram/dev/server/API/user-info/phone-number/README.md",
        "sector": "miniprogram/dev/server",
        "sectorLabel": "服务端",
        "sectorFullLabel": "小程序 > 服务端",
        "title": "用户信息-手机号 接口列表",
        "preview": "\"接口名称\": \" 获取手机号\", \"请求路径\": \"/wxa/business/getuserphonenumber\"……",
        "url": "https://developers.weixin.qq.com/miniprogram/dev/server/API/user-info/phone-number/"
      }
    ]
  }
}
```

从返回能看出：`path` 传给 `read_doc`；`sectorFullLabel` 帮助判断平台（这里小游戏 API 排在前面，查小程序实现时应优先选 `sectorFullLabel` 为「小程序 > …」的结果）；`url` 用于最终引用。

使用建议：

- 先用用户原句搜；结果不理想再拆关键词。
- 同一功能的不同叫法会自动一并检索，不必反复猜词。
- 结果里的 `path` 才能传给 `read_doc`，不要自己拼路径。
- 运营规范、行业资质、类目准入、审核政策类问题，也必须先用 `search_docs` 找到官方规则原文，不能只查 FAQ。

## 3. read_doc

用途：读取 Markdown 文档正文，支持分片续读和按标题跳读。

参数：

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `path` | string | 是 | 来自 `search_docs` 或 `list_directory` 的路径 |
| `offset` | number | 否 | 起始字符位置，默认 0 |
| `limit` | number | 否 | 单次最大字符数，默认 10000，上限 100000 |
| `lang` | string | 否 | 语言模式，见顶部「语言模式统一规则」；与搜索时保持一致 |

返回字段：

| 字段 | 说明 |
| --- | --- |
| `metadata.path` | 文档路径 |
| `metadata.url` | 官方线上链接 |
| `metadata.title` | 标题 |
| `metadata.sector` / `sectorLabel` | 板块 |
| `metadata.size` | 文档大小 |
| `metadata.totalChars` | 总字符数 |
| `metadata.lastModified` | 最后修改时间 |
| `chunk.offset` | 本次起始位置 |
| `chunk.length` | 本次返回长度 |
| `chunk.limit` | 本次限制 |
| `chunk.hasMore` | 是否还有后续 |
| `chunk.nextOffset` | 下一次应传的 `offset`；没有后续时为 `null` |
| `content` | 正文，长度不超过 `limit` |
| `headings` | 被截断时出现；每项含 `level`、`text`、`offset`。示例只列部分，实际返回 h1–h6 全部标题 |
| `notice` | 被截断时的提示；`offset` 越界只返回空正文（`hasMore:false`），不保证有提示 |

示例：

```bash
curl -s -X POST https://developers.weixin.qq.com/doc/api/tool/read_doc \
  -H "Content-Type: application/json" \
  -d '{"path":"miniprogram/dev/api/open-api/login/wx.login.md","limit":8000}'
```

返回示例（传 `limit: 300` 触发截断时的结构；`size` / `totalChars` / `offset` 随内容包变化）：

```json
{
  "ok": true,
  "result": {
    "metadata": {
      "path": "miniprogram/dev/api/open-api/login/wx.login.md",
      "url": "https://developers.weixin.qq.com/miniprogram/dev/api/open-api/login/wx.login.html",
      "sector": "miniprogram/dev/api",
      "sectorLabel": "API",
      "title": "wx.login",
      "size": 2730,
      "totalChars": 1866,
      "lastModified": "2026-11-09"
    },
    "chunk": { "offset": 0, "length": 300, "limit": 300, "hasMore": true, "nextOffset": 300 },
    "content": "# wx.login(Object object)\n\n> __以 Promise 风格 调用__：不支持……（已截断）",
    "headings": [
      { "level": 1, "text": "wx.login(Object object)", "offset": 0 },
      { "level": 2, "text": "功能描述", "offset": 577 },
      { "level": 2, "text": "参数", "offset": 733 },
      { "level": 2, "text": "示例代码", "offset": 1594 }
    ],
    "notice": "内容较长（共 1866 字符），本次返回第 0-300 字符。请用 offset=300 继续读取……也可按 headings[].offset 直接跳到目标章节。"
  }
}
```

从返回能看出：`chunk.hasMore: true` 表示未读完，用 `chunk.nextOffset`（300）续读；`headings` 里有「参数」在 offset 733，想直接看参数表就传 `offset: 733`，不必顺序翻页。

使用建议：

- 先看 `headings`，直接跳目标章节，不要从第一页顺序翻到底。
- 只读和问题相关的部分；无关文档不必读完。
- 如果 `content` 被截断，只信 `chunk.hasMore`，不要根据正文末尾猜是否读完。

## 4. list_directory

用途：浏览文档目录下的子目录和文件，文件列表分页。

参数：

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `path` | string | 否 | 目录路径；空字符串或省略表示根目录 |
| `page` | number | 否 | 页码，从 1 开始，默认 1 |
| `pageSize` | number | 否 | 每页文件数，默认 50，上限 200 |
| `lang` | string | 否 | 语言模式，见顶部「语言模式统一规则」 |

返回字段：

| 字段 | 说明 |
| --- | --- |
| `path` | 当前目录 |
| `directories` | 子目录数组 |
| `files` | 当前页文件数组，每项含 `name`、`type`、`title`、`url` |
| `totalDirectories` | 子目录总数 |
| `totalFiles` | 文件总数 |
| `page` / `pageSize` | 当前分页 |
| `hasMore` | 是否还有下一页 |
| `nextPage` | 下一页页码；没有时为 `null` |
| `notice` | 截断或越界提示 |

示例：

```bash
curl -s -X POST https://developers.weixin.qq.com/doc/api/tool/list_directory \
  -H "Content-Type: application/json" \
  -d '{"path":"miniprogram/dev/api/open-api/login","pageSize":50}'
```

使用建议：

- 大目录（数千个 FAQ、API 目录）不要逐页遍历；先用 `totalFiles` / `docCount` 判断规模，再改用搜索。
- `directories` 不分页但可能截断；出现截断提示时用更具体的 `path` 缩小范围。
- 目录里的文件 `name` 需要和当前 `path` 拼成完整路径后再传 `read_doc`。

## 5. search_knowledge

用途：搜索官方知识库（FAQ），返回条目和关联文档。

参数：

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `query` | string | 是 | 关键词或整句自然语言问题 |
| `limit` | number | 否 | 返回条数上限，默认 20 |
| `lang` | string | 否 | 语言模式，见顶部「语言模式统一规则」；英文模式只返回有英文版的条目 |

返回字段：

| 字段 | 说明 |
| --- | --- |
| `query` | 实际查询 |
| `terms` | 参与匹配的词 |
| `count` | **本次返回**的条数（≤ `limit`，不是总命中数） |
| `results[].id` | 条目 id，传给 `get_knowledge` |
| `results[].title` | 问题标题 |
| `results[].typeName` | 条目分类 |
| `results[].utime` | 更新时间 |
| `results[].path` | 知识库条目路径 |
| `results[].url` | 官方 FAQ 线上链接 |
| `results[].preview` | 回答摘要 |
| `results[].docs` | 关联官方文档数组 |

示例：

```bash
curl -s -X POST https://developers.weixin.qq.com/doc/api/tool/search_knowledge \
  -H "Content-Type: application/json" \
  -d '{"query":"session_key 过期","limit":5}'
```

返回示例（结构示意；`count` / 结果内容随内容包变化，仅保留 1 条）：

```json
{
  "ok": true,
  "result": {
    "query": "session_key 过期",
    "terms": ["session_key", "过期"],
    "count": 2,
    "results": [
      {
        "id": "e23dd2905cafe804",
        "title": "小程序登录中 session_key 可以下发给前端吗？",
        "typeName": "小程序-开发-指南",
        "utime": "2026-07-23 20:18:23",
        "path": "knowledge/e23dd2905cafe804.md",
        "url": "https://developers.weixin.qq.com/knowledge/e23dd2905cafe804.html",
        "preview": "不可以。会话密钥 session_key 是对用户数据进行加密签名的密钥……",
        "docs": [
          { "id": "1003836", "title": "小程序登录", "url": "https://developers.weixin.qq.com/miniprogram/dev/framework/open-ability/login" }
        ]
      }
    ]
  }
}
```

从返回能看出：`id` 传给 `get_knowledge` 读完整回答；`preview` 已包含结论时也要读详情再引用，不要拿摘要当全文；`docs` 是关联官方文档，需要操作步骤时顺着读。

使用建议：FAQ 适合回答“是否允许 / 为什么 / 常见坑”；需要参数表和操作步骤时，再读关联文档。运营规范、行业资质、审核政策类问题，FAQ 只作补充，不能替代官方规则原文。

## 6. get_knowledge

用途：按 id 读取 FAQ 的问题与完整回答。

参数：

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | 是 | 来自 `search_knowledge` 的 `results[].id` |
| `offset` | number | 否 | 起始字符位置，默认 0 |
| `limit` | number | 否 | 单次最大字符数，默认 10000，上限 100000 |

返回结构：与 `read_doc` 同形（`metadata` / `chunk` / `content`），但 `metadata` 字段为
`id` / `title` / `type` / `typeName` / `utime` / `path` / `url` / `docs` / `totalChars`，
**没有** `sector` / `size` / `lastModified`；被截断时只带 `notice`，**没有 `headings`**，请按 `chunk.nextOffset` 续读。

示例：

```bash
curl -s -X POST https://developers.weixin.qq.com/doc/api/tool/get_knowledge \
  -H "Content-Type: application/json" \
  -d '{"id":"b70203e536c6ebc9","limit":8000}'
```

使用建议：长回答按 `chunk.nextOffset` 续读；引用时附 FAQ 的 `url`。

## 7. list_knowledge_by_doc

用途：按文档反查关联 FAQ，回答“这篇文档有没有相关常见问题”。

参数：

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `doc` | string | 是 | 文档线上 URL、站内路径，或未上线文档的原 id |
| `page` | number | 否 | 页码，从 1 开始，默认 1 |
| `pageSize` | number | 否 | 每页条数，默认 20，上限 100 |

返回字段：

| 字段 | 说明 |
| --- | --- |
| `doc` | 查询用的文档标识 |
| `total` | 关联 FAQ 总数 |
| `page` / `pageSize` | 当前分页 |
| `hasMore` | 是否还有下一页 |
| `results` | FAQ 数组，含 `id`、`title`、`typeName`、`utime`、`path`、`url`、`docs` 等字段 |

示例：

```bash
curl -s -X POST https://developers.weixin.qq.com/doc/api/tool/list_knowledge_by_doc \
  -H "Content-Type: application/json" \
  -d '{"doc":"https://developers.weixin.qq.com/miniprogram/dev/framework/open-ability/login.html","pageSize":20}'
```

使用建议：

- 优先传 `search_docs` 结果里的 `url`。
- `total` 为 0 就是没有关联 FAQ，直接说明，不要编造。
- `hasMore` 为 `true` 时递增 `page` 继续查。

## 分页速查

| 工具 | 判断还有下一页 | 下一次参数 |
| --- | --- | --- |
| `read_doc` | `chunk.hasMore` | `offset = chunk.nextOffset` |
| `get_knowledge` | `chunk.hasMore` | `offset = chunk.nextOffset` |
| `list_directory` | `hasMore` | `page = nextPage` |
| `list_knowledge_by_doc` | `hasMore` | `page = page + 1` |
| `search_docs` | 无分页 | 用 `limit` 控制返回条数 |
| `search_knowledge` | 无分页 | 用 `limit` 控制返回条数 |

## 常见错误

| 返回/现象 | 原因 | 处理 |
| --- | --- | --- |
| `ok: false` | 参数不合法、路径不存在、条目不存在 | 读 `error`，修正参数，不要原样重试 |
| 搜索结果为空 | 词太窄、板块不对、语言不对 | 换短词、去 `sector`、确认 `lang` |
| `read_doc` 路径错误 | 用了猜测的路径 | 回到 `search_docs` 或 `list_directory` 取路径 |
| 正文不完整 | 被 `limit` 截断 | 按 `chunk.nextOffset` 续读 |
| FAQ 查不到 | 该问题没有 FAQ | 改用 `search_docs`，或明确说暂无 FAQ |
| 429 / 500 / 502 / 503 / 504 / 网络错误 | 请求过多或服务波动 | `scripts/wxdoc.mjs` 已自动退避重试（最多重试 2 次，共 3 次请求；优先遵守 `Retry-After`）；`Retry-After > 30s` 时直接提示需等待的秒数并退出，不提前重试。MCP/HTTP 直调时自行降低频率、稍后重试 |
| `检索繁忙`（`ok: false`） | doc-mcp 检索资源闸限频 | `scripts/wxdoc.mjs` 会自动短退避重试；直调时稍后重试，不要连续打 |
