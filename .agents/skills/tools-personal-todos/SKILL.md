---
name: tools-personal-todos
description: "管理 BN 本机个人待办和每日计划。由工作台命令层、用户明确请求或 BN 每日计划定时任务触发。"
metadata:
  command-actions: todo, capture, done
---

# 个人待办与每日计划

通过本目录的 `scripts/todos.py` 操作本机 SQLite。数据默认放在 `.agents/local-config/personal-todos/todos.sqlite3`。从工作台根目录执行命令，读取输出中的编号、内容、日期和关联。

## 执行

工作台命令层传入 `todo`、`capture` 或 `done` 动作和参数。菜单由 `.agents/commands/index.yaml` 提供。

- `#todo 内容` 或明确要求记录待办，执行 `python3 .agents/skills/tools-personal-todos/scripts/todos.py add '内容'`。用户给出日期时加 `--due YYYY-MM-DD`。按 BN 的登记填写 `--category` 和 `--ref`，关联已有任务编号或路径。
- `#todo` 或查看待办，执行同一脚本的 `list`，展示未完成项及编号。
- `#done T3` 或明确要求完成对应待办，执行 `done T3`。保留记录并移出未完成列表。编号不清楚时先列出让用户选。
- `#capture [范围]` 或明确要求把刚才事项记下来时，从指定范围或当前会话最近内容提取用户明确要求跟进、尚未完成的个人行动。排除举例、未采纳建议、已完成或取消事项及仅由他人负责的事项。讨论命令名称不触发记录。
- `#capture` 先运行 `list`，按行动含义查重，再把候选数组以 JSON 经标准输入传给 `capture`。每项包含 `text`、`explicit`、`state`、`owner`、`kind`，可附 `due`、`category`、`ref`。仅传有依据的事项，脚本还会按文字去重。回复新增编号及已有编号，空收集时说明没有新增。

这些命令在消息发送后识别。

## 每日计划

「BN 每日计划」定时任务触发本节。在本机 bean-workbench 使用上海日期运行脚本的 `plan --date YYYY-MM-DD`，取得待办及热任务的 README、最新交接路径。读取这些文件并结合 `task/registry.md` 判断哪些行动仍未完成。同一事项以较新交接中的完成状态为准。

先按行动含义合并重复项，保留任务来源和已有待办编号。将整理出的行动数组以 `text`、`due`、`ref` 字段经标准输入传给 `plan --date YYYY-MM-DD --sources -`，复核日期筛选。向用户列出逾期、当天和无日期的事项。三类都为空时，说明今天没有待办事项。

只生成计划供用户查看。执行计划中的行动、修改待办或任务、操作日历或外部服务均须另行请求。会话置顶按下节执行。

任务目录按 BN 的现有登记使用。个人待办留在本机私有配置目录。

## 完成后置顶会话

每次完成待办操作或生成每日计划后，回复前将本次执行所在的 Codex 会话移到侧栏「置顶」，并核验置顶结果。使用当前会话 ID，已置顶时可直接确认。置顶失败时，在回复中简要说明。
