# QBK1 投资日常

## 目标

维护 A 股仓位快照、美股持仓、估值分档、期权滚仓决策与实际权利金流水。财务资料从 [QAQ1 健身与睡眠日常](../QAQ1_health-sleep-sell-put/README.md) 迁入，训练与睡眠记录留在原任务。

## 文件入口

| 位置 | 内容 |
| --- | --- |
| `manifest.json` | 统一维护两地仓位。根层记录美股持仓和账户参数，`a_share` 记录同花顺投资账本的人民币资产、持仓和同步时间。 |
| `data/` | `vix-history.csv` 来自 [Cboe](https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv)，指数研究缓存见 `index-research/`。 |
| `private/<标的>.md` | 每个标的一张标的记录卡。新增时复制 [标的记录卡模板](../../../.agents/skills/finance-tools-investment/references/标的记录卡模板.md)。 |
| `private/logs/` | 日期命名的成交记录和每日持仓快照。 |
| `private/reports/` | 正式日报，按上海日期命名，同日更新为最新完整版本。 |

以上本机文件均由 Git 忽略。日报每晚上海时间 22:50 运行。按[日报模板](../../../.agents/skills/finance-tools-investment/references/日报模板.md)依次展示本周滚仓、A 股持仓、未来事件和投资故事。A 股持仓每天通过同花顺投资账本只读核对，成功后更新 `manifest.json` 的 `a_share`。未能更新时展示上次核实的快照和同步时间。会话和归档使用同一份正文。每日同时查询最近一周的 IBKR 实际成交，按成交 ID 去重补入 `private/logs/`。计算入口见[Skill 脚本](../../../.agents/skills/finance-tools-investment/scripts/README.md)。

投资授权和档位分别见[规则卡](plans/投资授权与账户规则卡.md)与 `private/<标的>.md`。

## 在研课题

- [VIX 恐慌与市场恢复研究](plans/VIX恐慌与市场恢复研究.md)跟踪不同 VIX 阈值下的下探、反弹与前高恢复，以及这些数据对按需分析和卖 Put 风险复核的价值。
