---
name: finance-tools-investment
description: 通过 IBKR 同步美股持仓并生成日报、按需只读查询同花顺投资账本中的 A 股账户数据、登记确认成交、按用户逐笔确认发起 IBKR 待审核指令，以及按需分析估值、VIX 和期权理论价。
metadata:
  short-description: 美股持仓日报、A股账户查询、成交记录和投资分析
---

# 理财分析

任务入口见 [QBK1 投资日常](../../../task/daily/QBK1_investment/README.md)。当前持仓和账户参数以任务的 `manifest.json` 为准，字段见 [manifest 模板](references/manifest.schema.json)。

## 每日持仓与成交补登

1. 通过 IBKR 只读查询持仓，核对合约、方向、数量和乘数。按标的整理正股、期权和标的价格。价格注明来源、取数时间和行情时点；行情时点未知填 `null`，价格未核实时整项填 `null`。
2. 持仓完整时，调用 `scripts/save_positions.py <已核 JSON> --task-dir <任务目录>`，保留账户参数并同步 manifest 和 `private/logs/YYYY-MM-DD-positions.json`。查询不完整时保留现有 manifest，日报未知字段填 `-`。
3. 按[日报模板](references/日报模板.md)生成本周滚仓、未来事件和投资故事，同一份正文在会话展示并归档到 `private/reports/YYYY-MM-DD.md`。快照和日报均按上海日期命名，同日保留最新一次成功结果。

4. 独立调用 IBKR 只读成交查询（`get_account_trades`，`period=DAYS_7`，窗口按 UTC）。把成功返回的 `{"trades":[...]}` 交给 `scripts/log_executions.py <成交 JSON> --task-dir <任务目录>`，按上海成交日补登尚未登记的实际成交。持仓查询失败仍可补登；成交查询失败时保留日志并完成日报。

每日授权覆盖只读持仓和最近一周的实际成交。订单和余额查询按各自授权执行。

## A 股账户数据

- 用户查询或分析本人 A 股账户时，使用已接入的同花顺投资账本 MCP（`TZZB`）读取账户数据；不要用启睿 MCP 的上市公司股东数据代替个人账户持仓。行情、财务和技术指标仍按需使用星耀数智或 `westock-data` 等市场数据工具。
- 每次查询先调用 `promptAccountSelection` 获取账户分组及账户 ID，再按返回的 `param` 选择正确参数。`fund_key`、`rzrq_fund_key`、`manual_id` 是股票账户分组，分别传入 `queryStockPosition` 的 `fundKey`、`rzrqFundKey`、`manualId`；手工基金账户 `fund_id` 和爱基金客户号 `cust_id` 分别传入 `queryFundAccount` 的 `fundId`、`custId`。不得混用不同分组的 ID，也不要将账户 ID 写入对话归档或普通报告。
- 多个基金账户调用 `queryFundAccount` 时，返回的 `account.username` 为空；需要区分账户时逐个查询，并依据本次传入的账户 ID 标注结果，不按用户名推断归属。
- 账户盈亏按需调用 `queryPnlSummary`；单日品种盈亏调用 `queryDayProfitSummary`；资金变动调用 `queryAssetChangeSummary`。`queryMoneyHistory` 是股票账户资金流水，不等于逐笔成交回报，不据此登记买卖成交。当前工具清单未提供银河证券网格策略参数、运行状态或触发日志查询；不得把普通持仓或资金流水描述成网格状态。
- `promptAccountSelection` 对 `fund_key` 和 `rzrq_fund_key` 返回的 `lastSyncTime` 是账本 PC 端最后同步时间。周末或柜台不可用时，可读取最近一次已同步数据，但必须注明这是历史快照及其同步时间，不能冒充当日实时持仓。时间为空或未提供时写明时点未核实。账户列表为空时停止持仓查询，不得用空参数继续查询或覆盖已有记录。
- 当前持仓文件 `manifest.json` 与 `save_positions.py` 按 USD 美股持仓设计，不将人民币账户数据混入其中，也不以 A 股查询结果改写该 Manifest。A 股查询结果用于当次分析；如需长期归档，先另行定义人民币账户快照结构和任务路径。

### 日报 IV 缓存

- 为正在比较的旧腿和目标新腿分别获取有效 IV。按标的写入 manifest 的 `holdings.<标的>.iv_cache`，键为 `YYYY-MM-DD|P或C|行权价`，值记录年化 IV 小数、真实行情时点 `as_of` 和来源 `source`。可核实的新值优先，持仓同步保留未刷到的缓存及原时点。
- 本次取得不到某腿有效 IV 时，可用同合约缓存。按美东交易所日历计算，从 IV 时点所在的交易日到报告时最近已完成的交易日，最多跨 3 个交易日，周末和休市日跳过，短市算一个交易日。时点未知、晚于估值时点、交易日距离无法核实或超过 3 日时，该腿 IV 填 `-`。日报在使用缓存的合约旁注明 IV 日期；回退不刷新缓存时间。

- 实时报价或有效缓存不足时，用户允许用近似 IV 粗估。优先参考同标的、相近行权价和期限的 IV（包括时点未核实的返回值），缺少参考时可采用明确标注的情景假设。逐腿注明年化 IV、来源或假设、已知时点，并给出 IV 变动对每张理论净收的影响。近似 IV 只用于本次情景，不写入有效 IV 缓存。其余必要输入无法合理设定时，结果填 `-`。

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
