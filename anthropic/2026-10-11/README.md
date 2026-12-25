# Anthropic IPO 底稿（起始版本 2026-10-11，信息复核至 2026-12-25）

2026-10-11 从 `D:/Quant/Financial Valuation & Modeling/midterm/anthropic_ipo_20260930/` 迁入，共 28 项原始内容；源文件夹已清空。原目录名虽含 20260930，Excel 和生成脚本的研究截止日实际为 2026-10-11。旧版底稿通过 Git 历史查阅。

| 入口 | 内容 |
|---|---|
| [估值工作簿](Anthropic_IPO_Basic_Valuation.xlsx) | 保留 Valuation / Comps / Inputs 三表；当前披露已同步至 12 月 25 日 17:30 北京的信息截点 |
| [演示 PDF](Anthropic_IPO_Valuation_Beamer.pdf) | 同步收入锚、DCF、最终定价及首日收盘 |
| [演示源文件](Anthropic_IPO_Valuation_Beamer.tex) | 本地 XeLaTeX 可编译 |
| [生成脚本](build_model.mjs) | 输出路径改为本目录，不再写回源文件夹 |

DCF EV 为 US$788.539bn，前瞻收入倍数法 EV 为 US$1,950bn。底稿起始日为 10 月 11 日，当前工作簿的信息复核截止已更新至 IPO 交割与 12 月 24 日已收盘行情，估值日仍假设为 12 月 31 日。历史 IPO 投资者讨论基准为 US$1,500bn；原 US$2,000bn 保留为历史压力情景。季度收入及年度假设对照已加入工作簿，US$64bn 仍为分析者假设。来源见[Git 提交历史](https://github.com/ericxuzhesheng/Zhipu-AI-Valuation/commits/main/)。

## 已纳入智谱项目

独立复算：`python scripts/anthropic_ipo_crosscheck.py`（从仓库根目录运行）。对应输入和结果位于 `data/anthropic_ipo_projection_input.csv` 与 `eventstudy/anthropic_ipo_*.csv`。可比表另抽取为 `data/anthropic_ipo_comps_reference.csv`。完整口径说明见 [Anthropic 对照](../../ANTHROPIC_COMPARISON.md)。

## 使用原始工作簿时的口径限制

- 14.657× 中位数来自 OpenAI 两个估值时点，并非两个独立同行。不同组混合 ARR、年度预测、NTM 收入及不同估值日期。
- Comps 中部分 EV 倍数结果被标成股权价值，使用前应补现金／债务桥。本项目不把它们合并进智谱的核心已成交交易区间。
- 2026 年收入输入为 64，未提供可复算的月度确认收入推导；原文「model output」不能当作已核验的推导证据。
- 经营亏损与净亏损可以因融资工具会计损益而不同，原表中「两种亏损不可能同时成立」的判断不采用。未公开 S-1 不代表不存在审计报表。
- 所有私有二级市场、IPO 目标及媒体转述按原来源性质保留，不能等同已完成融资；原可比输入未逐项独立证实。

`node_modules` 是指向 Codex 运行时的本机依赖链接；`.workbuddy` 保存迁入的本机记录，均不进入 Git。重新生成起始 Excel 会恢复底稿原有文字，请以上述说明及智谱集成结果为核对依据。

11 月 2 日 [S-1/A](https://www.sec.gov/Archives/edgar/data/2130357/000162828026068676/anthropicpbc-sx1ax1.htm)披露前三季度收入 US$33.242bn、经营亏损 US$1.260bn、净亏损 US$104.039bn（含融资公允价值损失 US$94.324bn）。经营现金流 US$6.569bn，扣 US$0.925bn 现金 capex 后为 US$5.644bn，不能等同 UFCF。包含短期及期后安排的总承诺约 US$895.4bn；不能与其组成项目重复相加。九月现金桥更新，12 月净现金零假设及经营预测保持不变。

11 月 10 日 [S-1/A 第 2 次修订](https://www.sec.gov/Archives/edgar/data/2130357/000162828026072484/anthropicpbc-sx1ax2.htm)披露初步区间 US$70–78，合计 825,000,000 股，其中发行人 801,351,354 股、售股股东 23,648,646 股。中点 US$74 下，发行人毛款 US$59.30bn、售股股东 US$1.75bn；后者不是公司所得。另有条件式 US$26bn 并行私募，合计预计净款 US$84.6bn，另拟支付约 US$3.8bn RSU 代扣款；均未视作已收到现金。拟转换 Amazon 本金 US$0.5793bn，不能假定全部 US$6.203bn 本金消失。10 月末收入 run-rate 约 US$81bn，不等于全年收入。区间毛款计算保留为活公式，原经营路径及十二月净现金零假设不变；US$1.5tn 仅作历史情景。

Anthropic 正式发行价为 US$83，11 月 19 日纳斯达克首日收于 US$97.17，较发行价上涨 17.1%。按正式招股书，基础发行公司毛款 US$79.38bn，售股股东毛款 US$1.96bn。计入 US$26bn 并行私募后，公司预计净募资 US$104.8bn，全额超配情景为 US$117.0bn。两种情景均另扣预计 US$4.3bn RSU 代扣款。按基础发行的 A 股与会计口径流通在外 N 股，首日股权价值代理为 US$1,202.3bn。截止北京时间 11 月 20 日 17:30，交割尚未纳入当期快照。 [价格与募资桥](../../eventstudy/anthropic_ipo_priced_bridge.csv)

Anthropic 于美国当地 11 月 20 日完成 IPO、全额超额配售和 US$26.0bn 并行私募。公司 IPO 毛款 US$91.58bn，含私募合计 US$117.58bn，售股股东另得 US$1.96bn。招股书估计公司净款 US$117.0bn，扣预计 RSU 代扣款后约 US$112.7bn。ANT 12 月 24 日收 US$157.05，较发行价高 89.22%。以招股书列示的 A 股和会计口径 N 股加全额超配推算，股权价值约 US$1,966.2bn。 11 月 25 日 16:10:29 美东时间提交的 8-K 对应北京时间 11 月 26 日 05:10:29，晚于该美股交易日收盘。用九月资产负债数据加上估计融资净增量，可得净现金代理 US$237.3bn，条件式股权 DCF US$1,025.8bn。该敏感性未滚动第四季度经营现金。[SEC 8-K](https://www.sec.gov/Archives/edgar/data/2130357/000162828026075973/ant-20261119.htm) · [交割与估值对账](../../eventstudy/anthropic_ipo_settled_bridge.csv)

### 上市后指数进展

12 月 21 日，ANT 纳入 Nasdaq-100，Claude Opus 5.6 和 Sonnet 5.6 同日上线，基础 API 挂牌价沿用前代。ANT 当日收 US$148.50，较前收跌 4.24%。指数调整与产品发布重叠，无法从单日涨跌拆出各自影响。下一批最多 3.03 亿股计划于 2027 年 1 月 5 日取得转售资格。[纳斯达克](https://www.nasdaq.com/press-release/nasdaq-announces-annual-reconstitution-nasdaq-100-indexr-2026-12-12) · [公司发布](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) · [正式招股书](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm)

补核 TeraWulf 于美东 12 月 16 日 17:06:54（北京时间 17 日 06:06:54）提交的 8-K。其子公司 Raylan Finance 为 52.5 亿美元票据定价，交割预计在 12 月 28 日，仍有先决条件。按约定，Anthropic 承担本金的 1.6875% 年息，若全额交割并存续一年，约为 **8,859 万美元**。这笔本金属于项目借款人。底稿在 Inputs 表 D242–D244 单列年化测算，现金桥和经营预测沿用原假设。此前报道的 170 亿美元芯片融资仍在单独跟踪。[交易对手 8-K](https://investors.terawulf.com/sec-filings/all-sec-filings/content/0001628280-26-079803/wulf-20261216.htm) · [行情核对](https://www.nasdaq.com/articles/stock-market-today-dec-24-anthropic-stock-hits-record-high-putting-its-2-trillion)

招股书所列 12 月 15 日转售资格涉及最多 3.03 亿股（A 股 1.74 亿、N 股 1.29 亿）。ANT 当日收 US$129.22（+4.88%），实际出售数量未见披露。彭博于美东 12 月 16 日 12:16（北京时间 12 月 17 日 01:16）报道约 US$17bn 芯片融资洽谈。截至本期未见相应交割披露，融资桥沿用已披露交易。[正式招股书](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm) · [彭博报道](https://news.bloomberglaw.com/tech-and-telecom-law/anthropic-seeks-17-billion-debt-deal-to-buy-nvidia-chips-1)

MSCI 全球标准指数大型股组、彭博美国股票指数和富时罗素美国指数分别于 12 月 1 日、2 日和 14 日生效，FTSE GEIS 于 21 日开盘纳入。 [指数公告与披露核验](../../data/disclosure_review_2026-12-25.csv)

Anthropic 于 12 月 10 日更新风险评估和部署审批说明。SEC 截至本期未见新定期财报，经营假设仍采用向 SEC 申报的财务披露和现有模型输入。[公司风险报告](https://www.anthropic.com/news/risk-report-updates)

### 企业渠道与经营披露

12 月 14 日，Anthropic 在日本和韩国推出 Claude 经销计划，首批九家合作方，并开放 Enterprise 模型路由测试。12 月 16 日，Claude for Outlook 向所有付费计划开放。12 月 17 日，合资格供应商可向合资格客户提供零数据留存测试选项。同日，公司另公布最高 1 亿美元的研究资助计划。资助额度、渠道上线和测试结果均未用于调整预测，因为相关支出时点、付费转化与增量收入尚未披露。[经销计划](https://claude.com/resources/articles/introducing-reseller-program) · [模型路由](https://claude.com/resources/articles/auto-model-router) · [Microsoft 365](https://claude.com/resources/articles/claude-for-microsoft-365-enterprise) · [合规功能](https://claude.com/changelog?feature=safeguards) · [公司新闻](https://www.anthropic.com/news)

[披露数据与发布时间](../../data/disclosure_review_2026-12-25.csv)
