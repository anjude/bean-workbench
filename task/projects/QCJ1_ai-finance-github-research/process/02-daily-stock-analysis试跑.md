# daily_stock_analysis 试跑

- 日期：2026-12-20（上海时间）
- 项目：[ZhuLinsen/daily_stock_analysis](https://github.com/ZhuLinsen/daily_stock_analysis)，提交 `bc82188b023a8f7080d2b6a9392ddd8aba913bd5`。
- 样例：[SOXX 原始试跑报告](../source/2026-12-20-SOXX-原始试跑报告.md)。报告仅用于评估工具，保留原文。

## 试跑与结果

- 在临时隔离目录获取项目并安装 Python 3.12 依赖。项目及环境位于 `/tmp/qcj1-dsa-sparse` 和 `/tmp/qcj1-dsa-venv`，系统清理临时目录后需重新准备。
- 按用户授权使用 DeepSeek API；密钥保存在工作台被 Git 忽略的 `.agents/local-config/ai-finance-research/deepseek.env`，文件权限为 600。
- `--dry-run --stocks SOXX --no-notify --no-market-review --force-run` 成功获取 Yahoo Finance 的 44 条日线，最后一条为 2026-12-18。
- 默认 DeepSeek 配置的首轮响应未通过项目 JSON 校验，报告未生成。使用项目 YAML 模型配置，将 `thinking.type` 设为 `disabled` 后重试，生成报告成功；无推送，未连接券商。
- 搜索服务未配置，报告没有新闻输入；用户实际持仓和期权信息也没有输入。

## 观察

- 报告可作为技术指标展示样例。它提供均线、成交量、支撑压力和风险清单，但缺少我们投资日报关注的事件与持仓上下文。
- 美股 ETF 的若干价格在文字中被写成「元」，实际应为美元；需核对数值单位。
- 报告将新闻搜索未配置写成「未搜索到近 3 日相关新闻」和「舆情中性」，容易让读者误解为完成了新闻检索。
- 报告提出具体仓位和止损建议，试跑没有输入用户仓位、成本或风险偏好，应视作工具生成内容。

## 2026-12-20 CRWV 试跑

- 使用与 SOXX 相同的项目版本及 DeepSeek 非思考模式运行 CRWV；Yahoo Finance 获取 44 条日线，最新为 2026-12-18。生成 [CRWV 原始报告](../source/2026-12-20-CRWV-原始试跑报告.md)。
- 运行时新闻搜索未配置，因此结合 [2026 年第三季度财报](https://investors.coreweave.com/news/news-details/2026/CoreWeave-Reports-Strong-Third-Quarter-2026-Results/)和 [2026 年 12 月融资公告](https://investors.coreweave.com/news/news-details/2026/CoreWeave-Advances-Financing-Strategy-to-Fund-Existing-Backlog-Through-2027/)单独补充公司背景。
- 原始报告的评分、买卖点及仓位建议由工具生成，缺少用户持仓与风险承受条件；高乖离率是描述历史价格位置，固定 5% 阈值和回踩结论是工具规则与模型判断。
