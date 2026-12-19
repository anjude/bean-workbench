# 投资 Skill 脚本

从工作台根目录运行，脚本读取本机数据并返回 JSON。

```bash
python3 .agents/skills/finance-tools-investment/scripts/vix_summary.py task/daily/QBK1_investment/data/vix-history.csv
python3 .agents/skills/finance-tools-investment/scripts/price_option.py /path/to/pricing-input.json
```

定价输入示例使用虚构参数。

```json
{
  "as_of": "2026-11-23T14:30:00Z",
  "spot": 100,
  "steps": 500,
  "leg": {
    "right": "P",
    "strike": 100,
    "expires_at": "2026-11-27T18:00:00Z",
    "volatility": 0.30,
    "rate": 0.04,
    "dividend_yield": 0
  }
}
```

计算滚仓时用同格式的 `old_leg` 和 `new_leg` 代替 `leg`，并给出整数 `contracts`、`multiplier`。两腿同一估值时点和股价；各自输入到期时间、年化 IV、连续复利年利率与连续股息率（小数）。有显著离散除息时，使用适用模型另算或标待数据。输出为美式 CRR 二叉树理论值，支持提前行权；整笔净收为新腿理论价减旧腿理论价乘张数和乘数。[CRR 原论文](https://bpb-us-w2.wpmucdn.com/u.osu.edu/dist/7/36891/files/2017/07/CRR79-1yy8av8.pdf)

VIX 脚本接收 CSV 路径，例如 `data/vix-history.csv`，输出最近三个收盘、点数变化和两个历史百分位。

核对完完整美股持仓后，用 `python3 .agents/skills/finance-tools-investment/scripts/save_positions.py /path/to/verified-manifest.json --task-dir task/daily/QBK1_investment` 同步 manifest 的美元字段和当日美股快照。输入沿用 manifest 根层的美元字段和账户参数。

核对完完整 A 股账户快照后，用 `python3 .agents/skills/finance-tools-investment/scripts/save_a_share_positions.py /path/to/verified-a-share.json --task-dir task/daily/QBK1_investment` 更新同一份 manifest 的 `a_share`。输入为 `a_share` 节点本身，带账本同步时间。两条命令共用写入锁。

每日成交补登调用 `python3 .agents/skills/finance-tools-investment/scripts/log_executions.py <成交结果.json> --task-dir task/daily/QBK1_investment`。输入为 IBKR 成交查询返回的 `{"trades":[...]}`，输出收到的条数、新增条数和更新的日志文件数。
