# HR 插件

工作台命令插件源码。通过 `$hr:help` 查看命令；通过 `$hr:command` 设计并加入新命令。

| 命令 | 用途 |
| --- | --- |
| `$hr:help` | 展示命令菜单 |
| `$hr:command` | 设计并维护插件命令 |
| `$hr:todo` | 查询、创建、更新、完成或取消 Superone 近期任务 |
| `$hr:capture` | 从明确范围收集未完成个人行动到 Superone |
| `$hr:task` | 选择创建工作台任务或进入已有任务 |
| `$hr:so` | 使用 Superone MCP 处理任务、目标、记录、物品、清单、组织和 Skill |

Superone MCP 连接由当前 Codex 本机配置提供，服务器名为 `superone`。授权 helper 与凭证保留在本机，不放进插件源码。Codex 插件 MCP 配置目前没有本机 `http_headers_helper` 对应字段，因此插件复用现有连接。

安装本机插件市场：

```sh
codex plugin marketplace add /Users/bean/workspace/bean-workbench/tools/hr-plugin
codex plugin add hr@bean-workbench
```
