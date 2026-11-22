---
name: finance-tools-investment
description: 同步美股持仓并生成日报、登记确认成交、按用户逐笔确认发起 IBKR 待审核指令，以及按需分析估值、VIX 和期权理论价。
metadata:
  short-description: 持仓日报、成交记录、挂单指令和投资分析
---

# 理财分析

任务入口见 [QBK1 投资日常](../../../task/daily/QBK1_investment/README.md)。当前持仓和账户参数以任务的 `manifest.json` 为准，字段见 [manifest 模板](references/manifest.schema.json)。

## 每日持仓与成交补登

1. 通过 IBKR 只读查询持仓，核对合约、方向、数量和乘数。按标的整理正股、期权和标的价格。价格注明来源、取数时间和行情时点；行情时点未知填 `null`，价格未核实时整项填 `null`。
2. 持仓完整时，调用 `scripts/save_positions.py <已核 JSON> --task-dir <任务目录>`，保留账户参数并同步 manifest 和 `private/logs/YYYY-MM-DD-positions.json`。查询不完整时保留现有 manifest，日报未知字段填 `-`。
3. 按[日报模板](references/日报模板.md)出表，同一份正文在会话展示并归档到 `private/reports/YYYY-MM-DD.md`。快照和日报均按上海日期命名，同日保留最新一次成功结果。

4. 独立调用 IBKR 只读成交查询（`get_account_trades`，`period=DAYS_7`，窗口按 UTC）。把成功返回的 `{"trades":[...]}` 交给 `scripts/log_executions.py <成交 JSON> --task-dir <任务目录>`，按上海成交日补登尚未登记的实际成交。持仓查询失败仍可补登；成交查询失败时保留日志并完成仓位表。

每日授权覆盖只读持仓和最近一周的实际成交。订单和余额查询按各自授权执行。

## 挂单与成交

- 发起指令前，按[理财策略](references/理财策略.md)核对合约、方向、张数、限价、有效期、覆盖与重复挂单。用户逐笔确认后创建待审核指令，由用户在 IBKR 提交。
- 用户告知已提交后，在手动会话只读核对订单回执与实际成交。查不到回执时标未核实。成交记录依据实际成交或用户明确确认；持仓差异只用于核对仓位。
- 将确认成交写入 `private/logs/YYYY-MM-DD-executions-来源.json`，按上海成交日和时点排序。只有报送日期时注明口径。按成交 ID 或确认事件 ID 去重，组合记录引用分腿成交 ID，汇总时计一次。按需从成交日志计算权利金。

## 按需分析

- 估值、档位、滚仓和组合风险按[理财策略](references/理财策略.md)分析。确认档位见任务 `private/<标的>.md`，VIX 和指数缓存位置见任务 README。
- 期权理论定价调用 `scripts/price_option.py`。输入估值时间、标的价、合约、波动率、利率和股息，返回单腿理论价或整笔滚仓理论净收。VIX 和定价示例见[脚本说明](scripts/README.md)。

## 维护

- 私有目录权限为 `700`，文件为 `600`。写入前直接检查私有路径和现有记录。
- 日报格式改模板，长期策略改策略文档，账户参数改 manifest。更新现行规则时检查相关入口和调度是否一致。
