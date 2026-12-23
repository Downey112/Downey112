<a href="https://downey112.github.io">
<picture>
<source media="(max-width: 600px)" srcset="assets/header-narrow.svg">
<img src="assets/header.svg" width="100%" alt="Luqman Hakim. AI engineer, grounded in statistics. Open to graduate roles in Kuala Lumpur from March 2027. The eleven letters of the name stand as the bars of a normal curve.">
</picture>
</a>

**[Portfolio](https://downey112.github.io)** · **[LinkedIn](https://linkedin.com/in/luqmansyahrulnizam)** · **[Literature Review app](https://luqman-literature-review-rag.streamlit.app/)** · **[Budget bot](https://belanjawan-bot-ut48esxousutb5xbp8ehqz.streamlit.app/)**

In a regression, the **residual** is what's left after the model has said everything it can. That's the part I like. I take a headline number, find the public data behind it, and look at what the average leaves out.

I'm Luqman Hakim Syahrulnizam, a final-year Statistics student at UiTM, graduating in February 2027. Until then I'm a Business Analyst intern at Alto Soft, where I wrote the requirements and 235 test cases for version 2 of a government system. **I'm looking for a graduate AI Engineer role in KL or the Klang Valley from March 2027.**

## I build AI that knows when to stop

An AI answer is only useful if you can check it. So each of these was marked against real questions, and the misses are on the chart too.

<picture>
<source media="(max-width: 600px)" srcset="assets/tests-narrow.svg">
<img src="assets/tests.svg" width="100%" alt="Every test question as one dot. Bursa Filing Agent: 8 right, 3 held back, 0 wrong. Belanjawan Bot: 33 of 34, up from 27. Datasheet RAG: 20 of 30, up from 13. GAIA Agent: 17 of 20.">
</picture>

| Project | What it does | Built with |
| :-- | :-- | :-- |
| [**bursa-filing-agent**](https://github.com/Downey112/bursa-filing-agent) | Reads Bursa Malaysia quarterly reports and trusts a balance sheet only if it balances. It held back three: one with garbled text, one with no total line and one scan. | LangGraph, Pydantic, MCP |
| [**belanjawan-bot**](https://github.com/Downey112/belanjawan-bot) · [try it](https://belanjawan-bot-ut48esxousutb5xbp8ehqz.streamlit.app/) | Answers questions on the 2026 and 2027 budgets with a page number, or declines. Keyword and meaning search with reranking took recall@5 from 0.794 to 0.971. | FastAPI, BM25, MiniLM, FlashRank |
| [**semicon-datasheet-rag**](https://github.com/Downey112/semicon-datasheet-rag) · [try it](https://semicon-datasheet-rag.onrender.com/docs) | Finds answers inside chip datasheets by keeping pin and register tables whole. | FastAPI, hybrid search |
| [**literature-review-rag**](https://github.com/Downey112/literature-review-rag) · [try it](https://luqman-literature-review-rag.streamlit.app/) | Turns research papers into a review table and deletes any statement it can't match to a word-for-word quote. | LangChain, FAISS, Streamlit |
| [**hf-agents-course-gaia**](https://github.com/Downey112/hf-agents-course-gaia) | Searches, reads and listens its way through 20 GAIA level-1 questions. Scored 85%. | smolagents, Gemini |

## Half of graduates, but not half of every field

Budget 2027 announced a RM2,500 pay floor for graduates, with no start date yet. In 2024, **49.7%** of first-degree graduates earned that or less. Split by field, the figure runs from 27.7% to 77.2%.

<picture>
<source media="(max-width: 600px)" srcset="assets/graduates-narrow.svg">
<img src="assets/graduates.svg" width="100%" alt="One hundred dots per field, showing the share of 2024 first-degree graduates earning RM2,500 a month or less. Education 77.2%, arts and humanities 75.0%, agriculture 73.3%, services 59.9%, science, maths and statistics 58.1%, social sciences 52.5%, business and law 47.5%, engineering 39.6%, health 39.4%, ICT 27.7%.">
</picture>

In simulation, the floor raises the graduate wage bill by 7.1% to 14.4%, depending on who is covered and how far the raises spread. The model is in [**fresh-grad-salary-model**](https://github.com/Downey112/fresh-grad-salary-model), and the chart's numbers are in [this CSV](data/graduates_at_or_below_rm2500.csv).

## Guess first, then open

Four questions where the data surprised me.

<details>
<summary><b>Which method catches the most shops that quietly raise prices by 20%?</b> Isolation Forest, ECOD, or a plain robust z-score?</summary>
<br>

**The plain z-score.** I planted 20% markups in 16.6 million shop prices. The z-score, comparing each shop with its peers, caught **21%** of the lasting ones. The two machine-learning methods caught 9% to 11%.

[**pricecatcher-anomaly**](https://github.com/Downey112/pricecatcher-anomaly) · Python, DuckDB, scikit-learn, Power BI

</details>

<details>
<summary><b>A perfect "90% range" sits a published paper's test. What does it score?</b></summary>
<br>

**About 53%.** The paper's scorecard rewards ranges for being wider than they need to be, which is how its recommended method wins. I also found three places where the released code differs from the paper and reported them to the authors, who haven't confirmed them yet.

[**ev-conformal**](https://github.com/Downey112/ev-conformal) · Python, conformal prediction · [the paper](https://arxiv.org/abs/2610.13588)

</details>

<details>
<summary><b>A model ranks who will quit. In how many of 45 cost scenarios is it worth acting on?</b></summary>
<br>

**Four.** In the rest, helping nobody or helping everybody did just as well. The ranking is modest (C-index 0.60), and what matters more is whether the retention programme works at all. One gap was clear: people on partly undeclared wages stayed a median 26 months, against 54.

[**hr-attrition-decision**](https://github.com/Downey112/hr-attrition-decision) · Python, lifelines, Power BI

</details>

<details>
<summary><b>The same 16 groceries: cheaper at the wet market or the hypermarket?</b></summary>
<br>

**The hypermarket**, at RM110.96 against RM126.58. But shops of the same type differ from each other more than the two types do, so which shop you pick matters more.

[**pricecatcher-retail-pricing**](https://github.com/Downey112/pricecatcher-retail-pricing) · Python, DuckDB, fixed-effects regression

</details>

## Seven years of trains

<picture>
<source media="(max-width: 600px)" srcset="assets/rail-narrow.svg">
<img src="assets/rail.svg" width="100%" alt="Daily riders on six Klang Valley rail lines from January 2019 to August 2026, one dot per line per day. Ridership collapses in March 2020 and recovers. The free month from 16 June 2022 is marked in yellow.">
</picture>

Free rides in June 2022 lifted Ampang by 19%, Kajang by 30% and the Monorail by 34%. When Kelana Jaya shut that November, the Monorail picked up 16%. Each claim was tested against 120 to 145 dates when nothing happened. The My50 pass didn't stand out from normal noise, so I make no claim about it. [**lrt-ridership-events**](https://github.com/Downey112/lrt-ridership-events)

## The rest of the sample

<details>
<summary><b>Malaysia, by the numbers</b>: jobs, trade, fuel, cost of living</summary>
<br>

| Project | What the data said |
| :-- | :-- |
| [**program-risk-my**](https://github.com/Downey112/program-risk-my) · [live](https://programriskmy.streamlit.app/) | At least 88% of labour-force graduates in every field had work in 2025. The fields differ far more in job quality. |
| [**malaysia-affordability-atlas**](https://github.com/Downey112/malaysia-affordability-atlas) | Buying a basic basket four times a month takes 30.8% of a low-income Kelantan household's income, and 10.6% in Selangor. Income explains the gap, not prices. |
| [**dosm_trade_engine**](https://github.com/Downey112/dosm_trade_engine) | In 320 months of trade data, 8 export months and 25 sector moves don't fit the pattern. |
| [**budi-pulse**](https://github.com/Downey112/budi-pulse) · [live](https://budi-pulse.streamlit.app) | Tracks the gap between market and subsidised fuel prices, twice a week. |
| [**belanjawan-2027-wage-cost-model**](https://github.com/Downey112/belanjawan-2027-wage-cost-model) | What a graduate hire costs an employer at RM2,000, RM2,500 and RM3,400, as an Excel model. |
| [**malaysia-inclusive-economy-blueprint**](https://github.com/Downey112/malaysia-inclusive-economy-blueprint) · [live](https://Downey112.github.io/malaysia-inclusive-economy-blueprint/) | Try out tax and wage ideas in the browser. |
| [**perasaan-malaysia**](https://github.com/Downey112/perasaan-malaysia) | Archives MetMalaysia's 7-day forecasts on a schedule. |
| [**korea-ai-bet**](https://github.com/Downey112/korea-ai-bet) | South Korea's chip exports grew about tenfold from early 2023, and higher prices made up 55% of the rise. |

</details>

<details>
<summary><b>Forecasts and decisions</b>: shops, customers, fraud, esports</summary>
<br>

| Project | What the data said |
| :-- | :-- |
| [**retail-demand-rt**](https://github.com/Downey112/retail-demand-rt) · [live](https://downey112.github.io/retail-demand-rt/dashboard/) | Walmart sales replayed through Kafka and Spark. Next-day error (WAPE) was 0.725 live, against 0.710 in the backtest. Stock and costs are simulated. |
| [**ecom-churn-basket**](https://github.com/Downey112/ecom-churn-basket) | Predicts which shoppers leave within 30 days (AUC 0.755, against 0.684 for recency alone) and finds 249 product bundles. |
| [**mpl-my-s18-ml-predictor**](https://github.com/Downey112/mpl-my-s18-ml-predictor) | SRG win the Mobile Legends title in 62.9% of 50,000 simulated brackets. Season averages leak the result, so the fair test is pre-match Elo (AUC 0.675). |
| [**Multi-Channel ROI**](https://github.com/Downey112/Multi-Channel-Retail-Demand-Forecasting-Marketing-ROI-Optimizer) | On simulated sales, my methods recover the true promotion effects and best budget, but not the ceiling of what advertising can do. |
| [**mongodb-rfm-analysis**](https://github.com/Downey112/mongodb-rfm-analysis) | Sorts 1,200 simulated customers by value in MongoDB, checked against pandas. |
| [**DSC651-TelcoChurn-PowerBI**](https://github.com/Downey112/DSC651-TelcoChurn-PowerBI) | Of 7,043 telco customers, 26.54% left, and 88.55% of the leavers were on monthly contracts. |
| [**ibm-ds-capstone-spacex**](https://github.com/Downey112/ibm-ds-capstone-spacex) | Predicts Falcon 9 landings, right on 83.3% of test launches. |
| [**audit-fraud-detection**](https://github.com/Downey112/audit-fraud-detection) | Looks for fraud that makes up 0.17% of transactions. |

</details>

<details>
<summary><b>Tools and apps</b></summary>
<br>

| Project | What it does |
| :-- | :-- |
| [**free-worker**](https://github.com/Downey112/free-worker) | MCP server that sends tasks to free AI models and switches when one runs out of quota. |
| [**threads-mcp**](https://github.com/Downey112/threads-mcp) | Lets an AI assistant read Threads, with no way to post. |
| [**wealthwatch**](https://github.com/Downey112/wealthwatch) · [live](https://wealthwatch-six.vercel.app) | Personal finance tracker with 53 automated tests. |
| [**the-residual**](https://github.com/Downey112/the-residual) · [live](https://the-residual-lilac.vercel.app) | A 3D site about the odd points in Malaysian open data. |
| [**esg-multiagent-auditor**](https://github.com/Downey112/esg-multiagent-auditor) | A design for agents that audit company emissions. |
| [**antigravity-github-ecosystem**](https://github.com/Downey112/antigravity-github-ecosystem) | Keeps my repositories healthy. |

</details>

**What I work in:** Python, SQL and R · LangGraph, MCP, RAG and retrieval evals · regression, survival analysis, conformal prediction and simulation · PostgreSQL, DuckDB, PySpark and Kafka · FastAPI, Streamlit, Docker and GitHub Actions · Power BI and Excel

<img src="assets/metrics.svg" width="480" alt="Languages used across my repositories, mostly Python, and a 3D calendar of my GitHub contributions over the last six months, refreshed daily.">

```
                        Model summary: luqman
======================================================================
Dep. variable:     answers you can check
No. observations:  34 projects, 33 with public code
Sample:            Oct 2023 - Feb 2027, B.Sc. (Hons.) Statistics, UiTM
Forecast:          AI Engineer, Kuala Lumpur, from March 2027
----------------------------------------------------------------------
Notes:
[1] Every number comes from a linked repository or from GitHub.
[2] Simulated data is labelled as simulated.
[3] The posters are drawn from the files in data/ and from test
    results by scripts/build_assets.py.
[4] The residual is the interesting part.
======================================================================
```
