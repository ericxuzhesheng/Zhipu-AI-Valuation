# Anthropic IPO：收入预期与现金流估值对照

本节采用另一个对话 **“Build Anthropic IPO valuation model”** 的最终模型，并用本仓库脚本独立复算。信息复核截止 **2026-12-25 17:30（北京时间）**；模型估值日假设为 **2026-12-31**，晚于智谱 12 月 24 日的实际市场价格。金额均为美元，表内单位为十亿美元（US$bn）。

10 月 11 日起始底稿保存在 [anthropic/2026-10-11](anthropic/2026-10-11/README.md)，包括[活公式 Excel](anthropic/2026-10-11/Anthropic_IPO_Basic_Valuation.xlsx)、[英文 Beamer](anthropic/2026-10-11/Anthropic_IPO_Valuation_Beamer.pdf)、TeX 源文件、模型生成脚本、核验结果与工作表预览。原来源为 `D:/Quant/Financial Valuation & Modeling/midterm/anthropic_ipo_20260930/`；本仓库的文件和数值复算不依赖该外部路径。

## 两种估值与两种事实口径

| 项目 | 数值 | 口径 |
|---|---:|---|
| 5 月已完成融资估值 | 965 | 公司公告的投后股权估值 |
| 5 月收入 run-rate | >47 | 公司公告的年化经营节奏，非全年已实现收入 |
| 原可比表收入倍数 | 20.5× | 965 / 47，保留在已完成私募交易组 |
| 2026 年收入锚 | 64 | 分析者假设，非公司全年业绩指引 |
| 2028 年收入预测中点 | 195 | 媒体报道 190–200 区间的中点 |
| 前瞻 EV / 2028 年收入 | 10× | 分析者假设，非观察到的同业中位数 |
| 收入倍数法 EV | 1,950.0 | 195 × 10 |
| DCF EV | 788.5 | 2027–2036 年 UFCF 与终值现值之和 |
| 历史 IPO 投资者讨论 | 约 1,500 | Reuters 报道，非公司定价或已成交估值 |
| 此前 IPO 股权预期 | 约 2,000 | 历史压力情景 |

Anthropic [5 月 28 日官方融资公告](https://www.anthropic.com/news/series-h)披露投后估值 US$965bn、收入 run-rate 超过 US$47bn；[6 月 1 日官方公告](https://www.anthropic.com/news/confidential-draft-s1-sec)确认向 SEC 提交保密 S-1 草案，未确定发行价格或股数。Reuters 的[2028 年收入预测报道](https://www.investing.com/news/stock-market-news/anthropic-ipo-valuation-hinges-on-190200-billion-2028-revenue-forecast-sources-say-4862222)以知情人士为来源，正文电头为 8 月 14 日、转载页为 8 月 17 日。上述预测不是经审计业绩。

Reuters 的[招股材料报道](https://www.streetinsider.com/Reuters/Exclusive-Anthropic%2BIPO%2Bprospectus%2Blays%2Bbare%2Bdeep%2Bdependence%2Bon%2BBig%2BTech%2Bpartners/27123187.html)于 9 月 29 日 16:52 EDT 发布，即北京时间 9 月 30 日 04:52，属于本期截止范围；约 US$2tn 目标仍按报道信息处理。它不替换已完成融资的 20.5× 可比值，也不加入原私募区间的中位数。

## 截止日内的新信息

[10 月 14 日官方公告](https://www.anthropic.com/news/singapore-office-opening)确认设立新加坡办公室，并与新加坡政府签署合作备忘录。公司列举 GovTech、DBS、Grab 等采用场景，但没有披露可直接映射到本模型的新增收入或现金流，因此不据此提高预测。

北京时间 10 月 15 日的 [Reuters 季度报道](https://uk.marketscreener.com/news/anthropic-s-q3-revenue-surges-45-to-nearly-17-billion-ce785dd2d08cf221)已纳入本期信息集。结构化观测与来源保存在 [披露输入](data/anthropic_ipo_disclosures_input.csv)。原 US$64bn 年度假设对照 S-1/A 的 Q1/Q2/Q3 合计收入 US$33.242bn，要求 Q4 收入 US$30.758bn，环比增长 81.4%；季度收入、年度收入与 run-rate 分别记录。

[Reuters 历史估值报道](https://www.aol.com/articles/exclusive-investors-temper-anthropic-ipo-210007000.html)于北京时间 10 月 16 日 05:00 首发，历史讨论基准为 US$1.5tn。完整时区、核验范围与取数限制见[Git 提交历史](https://github.com/ericxuzhesheng/Zhipu-AI-Valuation/commits/main/)。10 月 11 日为底稿起始日，当前工作簿及展示稿已纳入正式招股书与上市首日行情；原始状态可从 Git 历史恢复。

## 可复算的现金流假设

### 10 月 17—23 日跟进

[10 月 22 日 Reuters 报道](https://uk.marketscreener.com/news/anthropic-ipo-stands-alone-as-ai-market-jitters-sideline-others-ce785cdeda8cf026)继续讨论约 US$1.5tn，并称公司计划 11 月中旬上市、11 月 9 日当周开始营销，时间仍可能变化。该报道未提供已定价发行条款，原 DCF 与讨论基准保持不变。

此前新增 [18 日公益基金股权承诺](https://www.anthropic.com/news/public-benefit-fund)、[21 日 Duet 研究预览](https://claude.com/resources/articles/claude-duet)、[22 日 Google Cloud 渠道扩展](https://claude.com/resources/articles/claude-models-on-google-cloud-anthropic-managed)和 [Agent Skills 捐赠](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation)。5% 股权承诺仍待股东批准，未明确的最终股权安排不能直接转成 EV 折价或已发生稀释。产品进展没有披露增量收入，原经营路径继续使用显式假设。日期、来源及 23 日 Enterprise 公告的时区边界限制见 [进展表](data/anthropic_progress_2026-10-23.csv)。

**公开 S-1 已纳入**：[10 月 26 日公开申报](https://www.sec.gov/Archives/edgar/data/2130357/000162828026067168/anthropicpbc-sx1.htm)列示 2025 年收入 US$4.585bn、经营亏损 US$8.060bn；2026H1 收入 US$16.286bn、经营亏损 US$0.693bn、净亏损 US$80.748bn，其中融资工具公允价值损失 US$72.388bn。H1 经营现金流为 US$3.929bn，扣现金 capex 后为 US$3.447bn。年度报表经审计，中期数据未经审计。Q3 已由 11 月 2 日 S-1/A 的 US$16.956bn 替换媒体估计，11 月 10 日初步发行条款已由正式定价取代。本周直接读取 SEC HTML，核对了收入及融资工具公允价值损失；此前 PDF 转换件的完整核验记录保留。经营预测及 12 月净现金零假设不变，独立现金桥敏感性已更新至九月末。

### 保留的经营路径

2026 年 US$64bn 收入锚为分析者假设，不是公司全年业绩指引。2027–2036 年是十年显式预测期，现金流按年末折现；2037 年开始终值。输入逐年保存在 [预测输入](data/anthropic_ipo_projection_input.csv)。

| 年度 | 收入增长 | EBIT 利润率 |
|---|---:|---:|
| 2027 | 100.0% | 10% |
| 2028 | 52.34375% | 20% |
| 2029 | 35.0% | 25% |
| 2030 | 25.0% | 30% |
| 2031 | 20.0% | 32% |
| 2032 | 15.0% | 33% |
| 2033 | 10.0% | 34% |
| 2034 | 7.0% | 35% |
| 2035 | 5.0% | 35% |
| 2036 | 3.0% | 35% |

全期 D&A 与 capex 分别为当年收入的 3% 和 8%，二者相抵后的净现金投资为收入的 5%。对正 EBIT 计提 25% 现金税，不模拟亏损结转。营运资金是当年收入 2% 对应的余额，每年只扣除该余额的增量；它不是每年额外扣除收入的 2%。初始营运资金为 2026 年假设收入的 2%，即 US$1.28bn。2028 年收入增加 US$67bn，对应新增营运资金 US$1.34bn。

逐年现金流桥的关键年份如下，单位为 US$bn：

| 年度 | 收入 | EBIT 利润率 | 税后 EBIT | capex − D&A | ΔNWC | UFCF |
|---|---:|---:|---:|---:|---:|---:|
| 2027 | 128.00 | 10% | 9.60 | 6.40 | 1.28 | 1.92 |
| 2028 | 195.00 | 20% | 29.25 | 9.75 | 1.34 | 18.16 |
| 2030 | 329.06 | 30% | 74.04 | 16.45 | 1.32 | 56.27 |
| 2036 | 578.04 | 35% | 151.74 | 28.90 | 0.34 | 122.50 |

`UFCF = EBIT × (1 − 25%) + D&A − capex − ΔNWC`。

基准 WACC 为 12%、永续增长为 3%，均为分析者假设。终值沿用 35% EBIT 利润率和再投资比率。显式现金流现值 US$337.2bn，终值现值 US$451.4bn，合计 EV US$788.5bn，终值现值占 57.2%。2028 年收入为 US$195bn、UFCF 为 US$18.16bn。

净现金假设为零，正式定价下的募资估计另列，但期后现金消耗和最终摊薄口径尚未完成核对，因此不估计每股 IPO 价格。把模型 EV 与报道的股权目标比较只是一项示意检验。若固定 2027–2036 年显式现金流、终期收入、税率、投资比率、12% WACC 和 3% 永续增长，仅调整终期 EBIT 利润率以支撑历史 US$1.5tn 讨论值，所需利润率为 79.5%。历史 US$2tn 压力情景仍需 110.8%，约 111%。这不是实际利润预测；它说明这组固定收入和投资路径需要非常高的终期利润率。更高的收入路径、更早的利润改善、较低的投资需求或折现率都会改变约束，不能据此否定所有 US$2tn 情景。

## 折现率与终值增长敏感性

| WACC \ 永续增长 | 2% | 3% | 4% |
|---|---:|---:|---:|
| 10% | 982.1 | 1,074.3 | 1,197.3 |
| 12% | 739.8 | 788.5 | 849.4 |
| 14% | 581.9 | 610.2 | 644.1 |

该差异说明，以远期收入乘一个假设倍数，与逐年考虑利润、税和再投资成本，会得到不同的价值边界。高收入增长不足以单独证明现金流估值。

Reuters 招股材料报道列示 2025 年销售约 US$4.6bn、经营亏损超过 US$8bn，约 47% 销售来自 Amazon 与 Google 渠道，两大客户分别占收入约 12%；报道还提及早期超过 US$417bn 的长期算力承诺；10 月报道口径更新至至少 US$518bn。早期报道现由公开 S-1 补充；新数据及口径见上文和结构化 S-1 输入。租用算力、训练和渠道支付可能通过经营费用进入 EBIT 利润率，自有基础设施则可能形成 capex；同一费用不能在两处重复扣减。长期算力承诺也不自动等于当前有息债务，不能把全部承诺一次性列为当期 capex。另一方面，固定利润率和 capex 比率可能低估承诺支出的规模或时间安排。模型没有逐合同支出计划，无法证明当前假设完整覆盖这些承诺。

## 本地复算与集成位置

运行 `python scripts/anthropic_ipo_crosscheck.py`，生成 [逐年现金流](eventstudy/anthropic_ipo_projection.csv)、[估值汇总](eventstudy/anthropic_ipo_summary.csv)与[敏感性](eventstudy/anthropic_ipo_sensitivity.csv)。脚本对 US$788.539444400bn DCF EV 与 US$18.16bn 的 2028 年 UFCF 作数值核对。

论文与演示稿同步新版现金流，并加入可比口径检查。原智谱预测、WACC 和已完成融资可比区间保持原口径；该对照用于解释估值方法与经济假设的差异。

## 10 月 11 日底稿的使用边界

新版新增 Comps 表，保留前沿实验室、成长软件、neocloud 和大型平台四组。底稿可比行已抽取至 [参考表](data/anthropic_ipo_comps_reference.csv)，不进入智谱核心中位数。底稿的 14.657×「前沿实验室中位数」实际来自 OpenAI 的融资和二级市场两个估值，并不是两个独立公司；其他组混合日期、收入预测期与 EV/股权分子。因此只借鉴分层方法，不把 1.886 万亿美元的参考结果当作已完成融资或智谱目标价。

640 亿美元收入锚是代码中的固定输入。底稿称它依据 ARR 路径推导，但没有提供可复算的月度确认收入桥，本项目继续把它标记为分析者假设。底稿称「80 亿经营亏损与 420 亿亏损不可能同时成立」也不能直接采用：经营亏损与净亏损并非相同口径，需先核对融资工具会计损益。工作簿保留起始底稿结构，论文不引用该冲突判断。公开 S-1 包含经审计年度报表，经营亏损与净亏损仍须按不同口径解释。

迁入工作簿的研究日期为 10 月 11 日，但随附展示稿仍是 9 月 30 日版本。本次已同步展示稿的收入、现金流与 DCF 数字；旧版底稿与展示稿通过 Git 历史查阅，工作目录仅保留当前版本。

当前工作簿更新命令：先运行 `python scripts/anthropic_ipo_crosscheck.py`，再运行 `node scripts/refresh_anthropic_disclosures.mjs`。`build_model.mjs` 保留起始生成流程，重建后须应用上述披露更新。

11 月 2 日 [S-1/A](https://www.sec.gov/Archives/edgar/data/2130357/000162828026068676/anthropicpbc-sx1ax1.htm)披露前三季度收入 US$33.242bn、经营亏损 US$1.260bn、净亏损 US$104.039bn（含融资公允价值损失 US$94.324bn）。经营现金流 US$6.569bn，扣 US$0.925bn 现金 capex 后为 US$5.644bn，不能等同 UFCF。包含短期及期后安排的总承诺约 US$895.4bn；不能与其组成项目重复相加。九月现金桥更新，12 月净现金零假设及经营预测保持不变。

补核的 10 月 27—28 日官方进展包括 [GSA 渠道扩展](https://www.anthropic.com/news/expanding-partnership-gsa)、[科研机构额度计划](https://www.anthropic.com/news/ai-for-science-expands-foundations-research-institutions)与[药物研发合作研究](https://www.anthropic.com/research/early-progress-drug-development)。折扣、赠送额度和研究合作不等于确认收入，未据此上调经营预测。

11 月 10 日 [S-1/A 第 2 次修订](https://www.sec.gov/Archives/edgar/data/2130357/000162828026072484/anthropicpbc-sx1ax2.htm)披露初步区间 US$70–78，合计 825,000,000 股，其中发行人 801,351,354 股、售股股东 23,648,646 股。中点 US$74 下，发行人毛款 US$59.30bn、售股股东 US$1.75bn；后者不是公司所得。另有条件式 US$26bn 并行私募，合计预计净款 US$84.6bn，另拟支付约 US$3.8bn RSU 代扣款；均未视作已收到现金。拟转换 Amazon 本金 US$0.5793bn，不能假定全部 US$6.203bn 本金消失。10 月末收入 run-rate 约 US$81bn，不等于全年收入。区间毛款计算保留为活公式，原经营路径及十二月净现金零假设不变；US$1.5tn 仅作历史情景。

Anthropic 正式发行价为 US$83，11 月 19 日纳斯达克首日收于 US$97.17，较发行价上涨 17.1%。按正式招股书，基础发行公司毛款 US$79.38bn，售股股东毛款 US$1.96bn。计入 US$26bn 并行私募后，公司预计净募资 US$104.8bn，全额超配情景为 US$117.0bn。两种情景均另扣预计 US$4.3bn RSU 代扣款。按基础发行的 A 股与会计口径流通在外 N 股，首日股权价值代理为 US$1,202.3bn。截止北京时间 11 月 20 日 17:30，交割尚未纳入当期快照。 最终招股书按 US$0.6127bn Amazon 票据本金转股计算，剩余本金约 US$5.5903bn。股权价值代理排除全资子公司所持 846,840,960 股公益基金股份及未转换工具。历史 US$1.5tn 情景独立保留。[正式招股书](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm) · [价格与募资桥](eventstudy/anthropic_ipo_priced_bridge.csv)

Anthropic 于美国当地 11 月 20 日完成 IPO、全额超额配售和 US$26.0bn 并行私募。公司 IPO 毛款 US$91.58bn，含私募合计 US$117.58bn，售股股东另得 US$1.96bn。招股书估计公司净款 US$117.0bn，扣预计 RSU 代扣款后约 US$112.7bn。ANT 12 月 24 日收 US$157.05，较发行价高 89.22%。以招股书列示的 A 股和会计口径 N 股加全额超配推算，股权价值约 US$1,966.2bn。 11 月 25 日 16:10:29 美东时间提交的 8-K 对应北京时间 11 月 26 日 05:10:29，晚于该美股交易日收盘。用九月资产负债数据加上估计融资净增量，可得净现金代理 US$237.3bn，条件式股权 DCF US$1,025.8bn。该敏感性未滚动第四季度经营现金。[SEC 8-K](https://www.sec.gov/Archives/edgar/data/2130357/000162828026075973/ant-20261119.htm) · [交割与估值对账](eventstudy/anthropic_ipo_settled_bridge.csv)

### 上市后指数进展

12 月 21 日，ANT 纳入 Nasdaq-100，Claude Opus 5.6 和 Sonnet 5.6 同日上线，基础 API 挂牌价沿用前代。ANT 当日收 US$148.50，较前收跌 4.24%。指数调整与产品发布重叠，无法从单日涨跌拆出各自影响。下一批最多 3.03 亿股计划于 2027 年 1 月 5 日取得转售资格。[纳斯达克](https://www.nasdaq.com/press-release/nasdaq-announces-annual-reconstitution-nasdaq-100-indexr-2026-12-12) · [公司发布](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) · [正式招股书](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm)

补核 TeraWulf 于美东 12 月 16 日 17:06:54（北京时间 17 日 06:06:54）提交的 8-K。其子公司 Raylan Finance 为 52.5 亿美元票据定价，交割预计在 12 月 28 日，仍有先决条件。按约定，Anthropic 承担本金的 1.6875% 年息，若全额交割并存续一年，约为 **8,859 万美元**。这笔本金属于项目借款人。底稿在 Inputs 表 D242–D244 单列年化测算，现金桥和经营预测沿用原假设。此前报道的 170 亿美元芯片融资仍在单独跟踪。[交易对手 8-K](https://investors.terawulf.com/sec-filings/all-sec-filings/content/0001628280-26-079803/wulf-20261216.htm) · [行情核对](https://www.nasdaq.com/articles/stock-market-today-dec-24-anthropic-stock-hits-record-high-putting-its-2-trillion)

招股书所列 12 月 15 日转售资格涉及最多 3.03 亿股（A 股 1.74 亿、N 股 1.29 亿）。ANT 当日收 US$129.22（+4.88%），实际出售数量未见披露。彭博于美东 12 月 16 日 12:16（北京时间 12 月 17 日 01:16）报道约 US$17bn 芯片融资洽谈。截至本期未见相应交割披露，融资桥沿用已披露交易。[正式招股书](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm) · [彭博报道](https://news.bloomberglaw.com/tech-and-telecom-law/anthropic-seeks-17-billion-debt-deal-to-buy-nvidia-chips-1)

MSCI 全球标准指数大型股组、彭博美国股票指数和富时罗素美国指数分别于 12 月 1 日、2 日和 14 日生效，FTSE GEIS 于 21 日开盘纳入。 [指数公告与披露核验](data/disclosure_review_2026-12-25.csv)

Anthropic 于 12 月 10 日更新风险评估和部署审批说明。SEC 截至本期未见新定期财报，经营假设仍采用向 SEC 申报的财务披露和现有模型输入。[公司风险报告](https://www.anthropic.com/news/risk-report-updates)

### 企业渠道与经营披露

12 月 14 日，Anthropic 在日本和韩国推出 Claude 经销计划，首批九家合作方，并开放 Enterprise 模型路由测试。12 月 16 日，Claude for Outlook 向所有付费计划开放。12 月 17 日，合资格供应商可向合资格客户提供零数据留存测试选项。同日，公司另公布最高 1 亿美元的研究资助计划。资助额度、渠道上线和测试结果均未用于调整预测，因为相关支出时点、付费转化与增量收入尚未披露。[经销计划](https://claude.com/resources/articles/introducing-reseller-program) · [模型路由](https://claude.com/resources/articles/auto-model-router) · [Microsoft 365](https://claude.com/resources/articles/claude-for-microsoft-365-enterprise) · [合规功能](https://claude.com/changelog?feature=safeguards) · [公司新闻](https://www.anthropic.com/news)

[披露数据与发布时间](data/disclosure_review_2026-12-25.csv)
