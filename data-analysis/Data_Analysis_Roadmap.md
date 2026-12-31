# 🧭 Data Analysis Roadmap

**Author:** Youssef Ibrahim Mohamed Soliman  
**GitHub:** https://github.com/Yosef-Ibrahim  
**Email:** youssefibrahimelisely@gmail.com  
**Phone:** 01119834356

> **📍 You are here:** Home → 🟦 Data Analysis Track → Roadmap  
> **🔙 Before you:** [Data Analysis Track overview](./README.md)  
> **▶️ Next step:** Module 01 in §1 below → [Projects](./projects/README.md) when a module tells you to build

> A complete analyst path: 12 modules, in order, each ending with an output you
> can show. Study time is honest: ~10–12 weeks at 8–10 hours/week, or ~20 weeks
> at 4–5 hours/week. Excel, SQL and Python are all taught; none is assumed.

## 1. Recommended reading order

| Step | Module | Focus | Output you produce | Prerequisite | Time |
|---:|---|---|---|---|---|
| 01 | [Foundations & the question](#01--foundations--the-question) | metrics, KPI trees, data types, business questions | one-page metric tree for a real company | none | 3 h |
| 02 | [Excel / spreadsheets](#02--excel--spreadsheets) | formulas, lookups, pivot tables, cleaning in sheets | pivot + one-page summary in a workbook | 01 | 8 h |
| 03 | [SQL part 1](#03--sql-part-1--select-to-joins) | SELECT, WHERE, GROUP BY, JOINs, CASE | 25 queries over a real schema | 01 | 12 h |
| 04 | [SQL part 2](#04--sql-part-2--ctes-windows-and-dates) | subqueries, CTEs, window functions, dates, performance basics | top-N per group + retention query | 03 | 14 h |
| 05 | [Python + pandas](#05--python--pandas) | reading files, filtering, groupby, merge, pivot, datetime | a notebook that reproduces your SQL answers | 03 | 14 h |
| 06 | [Data cleaning & quality](#06--data-cleaning--quality) | missing, duplicates, types, outliers, QA checklist | cleaned dataset + quality scorecard | 05 | 8 h |
| 07 | [Statistics for analysts](#07--statistics-for-analysts) | descriptive stats, distributions, correlation, CI, hypothesis tests, A/B tests | A/B test readout with a decision | 01, 05 | 14 h |
| 08 | [Visualisation & storytelling](#08--visualisation--storytelling) | chart choice, annotation, the written memo | 3 charts + 1-page memo | 05, 07 | 8 h |
| 09 | [Analyst workflows](#09--analyst-workflows) | funnel, cohort/retention, segmentation/RFM, time series, variance analysis | one analysis per workflow | 04, 05, 07 | 12 h |
| 10 | [Analytics engineering](#10--analytics-engineering) | SQL models, dbt concepts, reproducible reporting, git | versioned report pipeline | 04, 05 | 8 h |
| 11 | [BI tools & dashboards](#11--bi-tools--dashboards) | Power BI / Streamlit, dashboard design, refresh | a published dashboard | 08, 09 | 12 h |
| 12 | [Portfolio & interviews](#12--portfolio-take-home-tests--interviews) | case studies, SQL tests, take-home structure, communication | 3 portfolio pieces + 1 mock take-home | 01–11 | ongoing |

**Project tie-in**

| Module | Build |
|---|---|
| 01–04 | [Project 01 — Retail Sales Analysis](./projects/01-retail-sales-analysis/) |
| 04–05 | [Project 02 — Cohort Retention Analysis](./projects/02-cohort-retention-analysis/) |
| 05–07 | [Project 03 — A/B Test Analysis](./projects/03-ab-test-analysis/) |
| 03–05, 09 | [Project 04 — Funnel Conversion Analysis](./projects/04-funnel-conversion-analysis/) |
| 05–06, 10 | [Project 05 — Data Quality Audit](./projects/05-data-quality-audit/) |

## 2. Two schedules

**Fast track (5 weeks, full-time-ish, 25 h/week)** — for people who already
code or already use Excel.

| Week | Modules | Deliverable |
|---:|---|---|
| 1 | 01, 02, 03 | metric tree + SQLBolt completed + first 10 SQL queries |
| 2 | 04, 05 | project 01 finished with SQL and pandas |
| 3 | 06, 07 | project 03 finished + project 05 audit |
| 4 | 08, 09 | project 02 and project 04 finished |
| 5 | 10, 11, 12 | dashboard + portfolio polish + mock SQL interview |

**Standard track (12 weeks, 8–10 h/week)** — one module per week, one project
every two weeks, interview practice from week 8.

## 3. How to study each module

1. Read the module's **topics** list and write one sentence per topic in your own words.
2. Watch or read **one** resource from the module list. Do not collect five courses.
3. Do the **practice** step. Practice is writing queries/code, not watching.
4. Produce the **output** artifact. If you cannot produce it, repeat step 3.
5. Add the artifact to your portfolio folder and move to the next module.

---

## 01 — Foundations & the question

**Why:** Most wrong analyses answer the wrong question correctly. An analyst
starts with the decision, then the metric, then the data.

**Topics**

- The decision-first loop: decision → question → metric → data → analysis → recommendation.
- Metric definitions: additive vs ratio vs average metrics; numerator/denominator; deduplication.
- KPI trees: revenue = traffic × conversion × average order value; breaking a goal into drivers.
- Data types and grains: what one row means (the grain), keys, facts vs dimensions.
- Common traps: goodhart's law, survivorship bias, vanity metrics, correlation vs causation.
- Data ethics: PII, aggregation thresholds, honest charting.

**Practice:** pick a company you know (a local shop, a delivery app). Draw its
metric tree on one page: goal at the top, 3 levers, 2 sub-metrics each. Write
the exact definition of each metric (numerator, denominator, filter).

**Output:** `metric_tree.md` — one page, your name on it.

**Resources (verified)**

| Type | Resource | Notes |
|---|---|---|
| 📺 | [Data Analysis with Python — Full Course](https://www.youtube.com/watch?v=r-uOLxNrNk8) — freeCodeCamp | The big-picture pass: what an analysis looks like from load to report. Watch the first hour in this module. |
| 📺 | [Data analysis in Python with pandas](https://www.youtube.com/playlist?list=PL5-da3qGB5ICCsgW1MxlZ0Hq8LL5U3u9y) — Data School | Real datasets, real questions. Use as an on-demand lookup. |
| 📄 | [SQL Reference — data modeling](../data-engineering/02-data-modeling-and-databases/Data_Modeling_Databases.md) and [SQL Reference](../data-engineering/03-sql/SQL_Reference.md) | How tables, keys, and grains are designed; read before module 03. |

**Checkpoint:** you can explain why "average revenue per user" can rise when
revenue falls (mix shift). If not, re-read the topic list.

---

## 02 — Excel / spreadsheets

**Why:** Most companies still run on spreadsheets. Analysts are hired to be
faster and more reliable than the spreadsheet owner, not to replace it.

**Topics**

- Structure first: one header row, one table per sheet, no merged cells in data.
- Formulas you must know cold: `SUM`, `AVERAGE`, `COUNTIF(S)`, `SUMIF(S)`, `IF`, `IFERROR`, `XLOOKUP` (or `INDEX`+`MATCH`), `TEXT`, `DATE`.
- Text/date cleaning: `TRIM`, `CLEAN`, `LEFT/RIGHT/MID`, `TEXTSPLIT` / `Text to Columns`, custom date formats.
- Pivot tables: rows, columns, values (sum vs count vs distinct), filters, slicers, `% of grand total`, calculated fields.
- Conditional formatting, data validation, removing duplicates.
- Charts in Excel: column, line, stacked bar; when each lies.
- Absolute references (`$A$1`) and filling formulas down a table.

**Practice:** take any messy CSV (export a sheet from project 05), clean it in
Excel, build a pivot by month × category, add a line chart, write 3 findings.

**Output:** `excel_workbook.xlsx` with a Clean sheet, a Pivot sheet, a Summary sheet.

**Resources (verified)**

| Type | Resource | Notes |
|---|---|---|
| 🎬 | [Excel video training](https://support.microsoft.com/en-us/office/excel-video-training-9bc05390-e94c-46af-a5b3-d7c22f6990bb) — Microsoft Support | Official short videos per skill: formulas, tables, pivots, charts. Watch only the ones you need. |
| 📄 | [Pandas Reference](../Libraries/Pandas/Pandas_Reference.md) | The same operations in Python; read after you can do them in Excel. |

**Checkpoint:** given a 50k-row table with 3 duplicate issues and inconsistent
dates, you can produce a correct monthly pivot in under 10 minutes.

---

## 03 — SQL part 1 — SELECT to JOINs

**Why:** SQL is the language analysts use to get data. It is the single most
asked-for skill in analyst interviews.

**Topics**

- `SELECT`, `DISTINCT`, `WHERE`, `IN`, `BETWEEN`, `LIKE`, `IS NULL`, `ORDER BY`, `LIMIT`.
- Aggregation: `COUNT`, `SUM`, `AVG`, `MIN`, `MAX`, `GROUP BY`, `HAVING` (and the difference from `WHERE`).
- `CASE WHEN` — conditional columns and pivoting by hand.
- Joins: `INNER`, `LEFT`, `FULL`, `CROSS`; join keys; why a join can duplicate rows (fan-out); anti-joins via `LEFT JOIN … WHERE key IS NULL`.
- Grain discipline: "what is one row of this result?" before writing the query.
- `NULL` behaviour: `NULL = NULL` is not true; `COALESCE`; `COUNT(col)` vs `COUNT(*)`.

**Practice:** SQLBolt lessons 1–18, in order. Then, on a real dataset (the
project 01 schema), answer 10 business questions in `queries.sql`.

**Output:** `queries.sql` with 10 commented queries and the result of each.

**Resources (verified)**

| Type | Resource | Notes |
|---|---|---|
| 🧪 | [SQLBolt](https://sqlbolt.com/) | 18 interactive lessons in the browser. Do all of them. |
| 🎬 | [SQL for Data Analysis](https://www.youtube.com/watch?v=kb-_GbpH3sQ) — بالعربي Big Data | Arabic pass over the same material. Pairs with the SQL Reference. |
| 🧪 | [sql-practice.com](https://www.sql-practice.com/) | 69 problems on hospital and Northwind-style schemas, no signup. |
| 🧪 | [Intro to SQL — Kaggle Learn](https://www.kaggle.com/learn/intro-to-sql) | BigQuery course with exercises; good after SQLBolt. |
| 📄 | [SQL Reference](../data-engineering/03-sql/SQL_Reference.md) | Written reference for syntax and examples used in the repo. |

**Checkpoint:** you can explain why `WHERE` runs before `GROUP BY` and write a
`LEFT JOIN` that keeps customers with zero orders.

---

## 04 — SQL part 2 — CTEs, windows, and dates

**Why:** Senior analyst questions live here: top-N per group, month-over-month
growth, running totals, retention, first/last purchase.

**Topics**

- Subqueries (scalar, `IN`, correlated) and when a `JOIN` is clearer.
- CTEs (`WITH`) and readable multi-step queries.
- Window functions: `ROW_NUMBER`, `RANK`, `DENSE_RANK`, `LAG`, `LEAD`, `SUM/COUNT OVER`, `PARTITION BY`, frames (`ROWS BETWEEN`).
- Date logic: truncating to month (`STRFTIME` in SQLite, `DATE_TRUNC` in Postgres), date differences, half-open ranges `[start, end)`.
- Top-N per group pattern: window rank in a CTE → filter `rank <= N`.
- New vs returning: first purchase date per customer → join back.
- Performance basics: `EXPLAIN`, indexes, `SELECT *` vs explicit columns, filtering before aggregating.

**Practice:** [PostgreSQL Exercises](https://pgexercises.com/) — full set; then
write a top-3-products-per-category query and a month-over-month growth query.

**Output:** `advanced_queries.sql` — top-N per group, MoM growth, running total,
first-purchase cohort label.

**Resources (verified)**

| Type | Resource | Notes |
|---|---|---|
| 🧪 | [PostgreSQL Exercises](https://pgexercises.com/) | 71 exercises up to window functions and recursive queries. The best depth for this module. |
| 🧪 | [HackerRank — SQL](https://www.hackerrank.com/domains/sql) | Graded challenges by topic. Use as weekly timed practice. |
| 🧪 | [DataLemur](https://datalemur.com/) | Interview-style SQL questions (free tier). Start here after the exercises. |
| 📄 | [Advanced SQL](../data-engineering/04-advanced-sql/Advanced_SQL.md) | CTEs, views, procedures, triggers, windows, cursors. |

**Checkpoint:** you can write "the second order of every customer" from scratch
without looking up the syntax.

---

## 05 — Python + pandas

**Why:** SQL answers questions in the warehouse. pandas answers questions SQL
cannot: modelling-ish transformations, quick charts, messy files, automation.

**Topics**

- Python essentials: variables, lists/dicts, loops, functions, f-strings, imports, errors, virtual envs.
- pandas: `Series`/`DataFrame`, `read_csv`, `head/info/describe`, selecting columns and boolean filters, `loc`/`iloc`.
- Cleaning: `isna`, `fillna`, `dropna`, type conversion (`to_numeric`, `to_datetime`), `astype('category')`, string methods, `rename`, `duplicated`.
- Reshaping: `groupby().agg()`, `merge` (how + validate), `concat`, `pivot_table`, `melt`, `crosstab`.
- Dates: `dt.year/month/dayofweek`, resampling (`resample('M')`), rolling windows.
- Sorting, `nlargest`, `rank(method=…)`, `query`.
- Making results readable: `to_markdown`, `round`, writing CSV/Parquet.

**Practice:** reproduce 5 of your SQL answers from module 04 in pandas on the
same dataset, and verify the numbers match exactly.

**Output:** `notebook.ipynb` or `src/analysis.py` that prints the same tables
as your SQL.

**Resources (verified)**

| Type | Resource | Notes |
|---|---|---|
| 🎬 | [Complete Python Pandas Data Science Tutorial](https://www.youtube.com/watch?v=2uvysYbKdjM) — Keith Galli | Loading, filtering, groupby, merging, dates. The practical pass. |
| 🧪 | [pandas — Kaggle Learn](https://www.kaggle.com/learn/pandas) | Interactive and graded. Good companion to the video. |
| 📄 | [10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html) | Official short reference; keep it open. |
| 📄 | [Pandas Reference](../Libraries/Pandas/Pandas_Reference.md) · [NumPy Reference](../Libraries/NumPy/NumPy_Reference.md) | Repo references for the same material. |
| 📄 | [EDA Methods Reference](<../Data analysis using python/Guides/EDA_Methods_Reference.md>) | The checklist of first steps on any new dataset. |

**Checkpoint:** you can take a CSV with mixed date formats and a string price
column and return a clean monthly revenue table in under 15 minutes.

---

## 06 — Data cleaning & quality

**Why:** Garbage in, confident garbage out. Analysts are trusted because their
numbers survive a second look.

**Topics**

- Profiling: shape, dtypes, missing rate, duplicates (full row and key), cardinality, ranges, value_counts for categoricals.
- Missing data: MCAR/MAR/MNAR intuition; drop vs impute (median/mean/mode/forward-fill); flag missing instead of hiding it.
- Duplicates and grain: full-row duplicates vs duplicate keys with conflicting values; dedupe rule must be written down.
- Type hygiene: dates, numbers with commas/currency, booleans as strings, inconsistent categories (`"Egypt"`, `"egypt "`, `"EG"`).
- Outliers: when a value is a data error vs a real tail; IQR and z-score; winsorising vs removing; never silently cap.
- Validation rules: non-negative quantities, price > 0, date not in the future, email format, referential integrity (every order's customer exists).
- A written quality scorecard: issue → count → severity → rule applied → after count.
- Defence in depth: assert checks in code, `pytest` for cleaning rules.

**Practice:** audit a deliberately messy file (project 05), list every issue
before touching it, clean it, then prove each fix with a before/after count.

**Output:** `quality_report.md` — before/after table for every issue.

**Resources (verified)**

| Type | Resource | Notes |
|---|---|---|
| 🧪 | [Data Cleaning — Kaggle Learn](https://www.kaggle.com/learn/data-cleaning) | Hands-on: missing, scaling, parsing, inconsistent text, char encoding. |
| 📺 | [Exploratory Data Analysis using Python](https://www.youtube.com/watch?v=KeVlGtU8Zjs) — بالعربي Big Data | Arabic EDA walkthrough, pairs with the EDA checklist. |
| 📄 | [EDA Methods Reference](<../Data analysis using python/Guides/EDA_Methods_Reference.md>) | Missing, duplicates, cardinality, outliers — the checklist. |

**Checkpoint:** for any issue you fixed, you can say how many rows it affected
and how you verified the fix.

---

## 07 — Statistics for analysts

**Why:** Analysts decide whether a difference is real. Without statistics,
every dashboard comparison is a guess.

**Topics**

- Descriptive stats: mean vs median, percentiles, variance/std, skew, IQR.
- Distributions: normal, binomial, Poisson intuition; sampling distributions; the standard error.
- Confidence intervals: what a 95% CI actually means; proportions (Wilson) and means (t).
- Hypothesis tests: null/alternative, p-value, alpha, type I/II errors; two-proportion z-test, t-test (Welch), chi-square for categorical independence, Mann-Whitney for non-normal.
- A/B testing: primary metric, guardrail metrics, sample size and power (and why peeking is invalid), multiple testing (Bonferroni/Holm), practical vs statistical significance, segment analysis as exploratory (not confirmatory).
- Correlation vs causation: confounders, Simpson's paradox; regression as description (slope, R²) and when not to interpret it causally.
- Practical tool: `scipy.stats` (`ttest_ind`, `chi2_contingency`, `norm`), `statsmodels` for regression.

**Practice:** run project 03's A/B analysis. Write the decision rule **before**
looking at the p-value. Then read the same test from a textbook and compare.

**Output:** `ab_test_readout.md` — effect, CI, p-value, guardrails, decision, limitation.

**Resources (verified)**

| Type | Resource | Notes |
|---|---|---|
| 📺 | [Statistics Fundamentals](https://www.youtube.com/playlist?list=PLblh5JKOoLUK0FLuzwntyYI10UQFUhsY9) — StatQuest | Intuition first: distributions, standard error, CI, p-values, t-tests, ANOVA. |
| 📺 | [Statistics Course for Data Science / Data Analytics](https://www.youtube.com/playlist?list=PLqzoL9-eJTNBZDG8jaNuhap1C9q6VHyVa) — MarinStatsLectures | Applied pass, in the order tests are actually used. |
| 🧪 | [Statistics in Python — Scientific Python Lectures](https://lectures.scientific-python.org/packages/statistics/index.html) | Runnable: pandas → t-tests → ANOVA → statsmodels regression. |
| 🎬 | [A/B Testing — Crash Course with Case Study](https://www.youtube.com/watch?v=KZe0C0Qq4p0) — freeCodeCamp | Hypotheses → sample size → test → full Python case study. |
| 📄 | [SciPy stats docs](https://docs.scipy.org/doc/scipy/) · [statsmodels docs](https://www.statsmodels.org/stable/index.html) | Function signatures for `ttest_ind`, `chi2_contingency`, OLS. |
| 📄 | [Statistics Reference](../data-science/statistics/Statistics_Reference.md) | Repo's ITI-based statistics guide. |

**Checkpoint:** you can explain to a manager (in 3 sentences, no jargon) what
"not significant" means and what it does not mean.

---

## 08 — Visualisation & storytelling

**Why:** A correct analysis that is hard to read changes no decision.

**Topics**

- Chart choice: comparison → bar; trend → line; distribution → histogram/box; part-to-whole → stacked bar (not pie unless 2–3 slices); relationship → scatter.
- Chart integrity: zero baseline for bars, truncated axes, dual axes, 3D charts, rainbow colour maps.
- Encoding order: position > length > angle > area > colour.
- Annotation: title = the takeaway ("Returns double in Q4"), subtitle = scope, data labels, reference lines.
- Small multiples and facets over 8 chart types.
- Colour: one highlight colour, grey everything else; colour-blind safe palettes.
- The written memo: context → question → finding (with the number) → "so what" → recommendation → next step → limitation. One page, no jargon.
- Matplotlib/Seaborn basics: `fig, ax`, `bar`, `line`, `hist`, `scatter`, `sns.barplot`, `sns.lineplot`, `savefig`, labels and titles.

**Practice:** take project 01's results and draw three charts; then write the
one-page memo. Get someone non-technical to read the memo and tell you the
recommendation back.

**Output:** `reports/figures/*.png` + `memo.md`.

**Resources (verified)**

| Type | Resource | Notes |
|---|---|---|
| 🧪 | [Data Visualization — Kaggle Learn](https://www.kaggle.com/learn/data-visualization) | Seaborn-based interactive course: chart type → aesthetics → choice. |
| 📄 | [Data Visualization Guide](<../Data analysis using python/Guides/Data_Visualization_Guide.md>) | Repo guide for choosing charts in EDA. |
| 📄 | [Matplotlib & Seaborn Reference](../Libraries/Matplotlib%20and%20Seaborn/Matplotlib_Seaborn_Reference.md) | Syntax examples for the plots you will draw. |
| 📄 | [Matplotlib docs](https://matplotlib.org/stable/) · [Seaborn docs](https://seaborn.pydata.org/) | Official references for styling and plot functions. |

**Checkpoint:** every chart you publish is titled with a finding, not with a
column name.

---

## 09 — Analyst workflows

**Why:** Five recurring analysis types cover most analyst jobs. Each has its
own traps.

**Topics**

- **Funnel:** define steps precisely; count sessions/users per step; step conversion and drop-off; segment by device/channel; avoid mixing users and sessions.
- **Cohort / retention:** signup cohort = month of first action; retention = active in month N since signup; retention matrix; average curve; churn = 1 − retention; LTV = ARPU × expected lifetime (gross margin caveat).
- **Segmentation / RFM:** recency, frequency, monetary value; quintile scoring; segment naming; why aggregate averages hide segments.
- **Time series basics:** trend, seasonality, noise; moving average; MoM and YoY growth; simple forecasting with caution; holiday effects.
- **Variance / root-cause analysis:** compare actual vs target, decompose by dimension (price × volume, mix), find the biggest contributor, confirm with the data.
- **Leakage in analysis:** don't count a customer in a month they hadn't signed up yet; don't include cancelled orders in revenue.

**Practice:** complete projects 02 and 04 (cohort + funnel). For each, write the
"so what" in one sentence.

**Output:** two reports with a cohort matrix and a funnel table, each with a recommendation.

**Resources (verified)**

| Type | Resource | Notes |
|---|---|---|
| 📄 | [Olist SQL + EDA project](../projects/08-olist-sql-eda/README.md) | Cross-track project with business metrics and cohort analysis on real e-commerce data. |
| 📄 | [Analytics SQL patterns in project 04](./projects/04-funnel-conversion-analysis/) · [project 02](./projects/02-cohort-retention-analysis/) | Runnable reference implementations of funnel and cohort. |
| 📺 | [Feature Engineering — Kaggle feature creation ideas](https://www.kaggle.com/learn/feature-engineering) | The "creating features with pandas" module helps with RFM and cohort columns. |

**Checkpoint:** you can explain the difference between a funnel conversion
counted by session and one counted by user.

---

## 10 — Analytics engineering

**Why:** A one-off notebook is not a deliverable. A reproducible report is.
Analytics engineering is the fastest-growing analyst skill (dbt, git, tested models).

**Topics**

- Git basics for analysts: commits, branches, pull requests, code review; never commit data or secrets.
- Reproducible project layout: `data/`, `src/`, `reports/`, `requirements.txt`, one command to regenerate every number.
- SQL models: staging → intermediate → marts; one model per table; documented grain and columns.
- dbt concepts: sources, models, `ref()`, tests (not null, unique, accepted values, relationships), lineage, documentation, `dbt build`.
- Data contracts and tests: assert row counts, uniqueness, freshness; fail loudly, never silently.
- Light orchestration: cron / Task Scheduler / Airflow concepts (details in [data-engineering](../data-engineering/10-data-pipelines/Data_Pipelines.md) and the [automation track](../automation/)).
- Documentation: a README that lets a teammate run your analysis in 5 minutes.

**Practice:** convert project 01 into a script pipeline: `make_data.py →
clean.py → queries.sql → results.md`, plus a git repository with two commits
(feature branch + merge) and a written README.

**Output:** a versioned repo where `python src/run.py` reproduces `results.md`.

**Resources (verified)**

| Type | Resource | Notes |
|---|---|---|
| 🧪 | [dbt Fundamentals](https://learn.getdbt.com/courses/dbt-fundamentals) — dbt Labs | Free ~5 h course: models, sources, tests, documentation, deployment. |
| 📺 | [Data Engineering Zoomcamp](https://www.youtube.com/playlist?list=PL3MmuxUbc_hJed7dXYoJw8DoCuVHhGEQb) — DataTalksClub | Watch the orchestration and dbt modules only (after this module's basics). |
| 🎬 | [Git and GitHub](https://www.youtube.com/watch?v=Q6G-J54vgKc) — بالعربي Big Data | init, commit, branches, remotes, pull requests. |
| 📄 | [Data Pipelines](../data-engineering/10-data-pipelines/Data_Pipelines.md) | ETL/ELT concepts and orchestration. |

**Checkpoint:** a teammate can clone your analysis repo and reproduce your
headline number in one command.

---

## 11 — BI tools & dashboards

**Why:** The dashboard is the product most analysts ship. It must load fast,
refresh reliably, and tell the truth.

**Topics**

- BI landscape: Power BI (most common in Egypt/Gulf enterprises), Tableau, Looker Studio (free), Apache Superset; Streamlit when the audience is technical.
- Data model in the BI tool: import vs direct query, star schema, relationships, date table.
- DAX / calculated fields basics (Power BI): measures vs calculated columns, `SUM`, `DIVIDE`, `CALCULATE`, time intelligence (`TOTALYTD`, `SAMEPERIODLASTYEAR`).
- Dashboard design: one question per page; KPI cards at the top; filters visible; no decoration; consistent number formats; colour has meaning.
- Performance: pre-aggregate in SQL; avoid high-cardinality visuals; limit refresh frequency.
- Publishing and refresh: workspace, scheduled refresh, row-level security basics, versioning.
- A free alternative: build the same KPI dashboard with Streamlit from a cleaned CSV.

**Practice:** build a 1-page sales dashboard (KPI cards + monthly trend + top
categories + region table) in Power BI Desktop or Streamlit from project 01's
cleaned data. Add one filter (region or channel).

**Output:** `dashboard.pbix` or `streamlit_app.py` + a screenshot in the README.

**Resources (verified)**

| Type | Resource | Notes |
|---|---|---|
| 📄 | [Introduction to Power BI](https://learn.microsoft.com/en-us/training/modules/introduction-power-bi/) — Microsoft Learn | Official free module: the interface, data model, visuals, publishing. |
| 📄 | [Power BI training path](https://learn.microsoft.com/en-us/training/powerplatform/power-bi) — Microsoft Learn | Next modules: modelling, DAX, dashboard design. |
| 📄 | [Project 01 — Retail Sales Analysis](./projects/01-retail-sales-analysis/) | The cleaned data and KPIs your dashboard should show. |

**Checkpoint:** a stranger opens your dashboard and can state the top finding
within 10 seconds without reading a README.

---

## 12 — Portfolio, take-home tests & interviews

**Why:** Skills are not the bottleneck; proof and communication are.

**Topics**

- Three portfolio pieces, each with README: question → data → method → result → recommendation → limitation. Quality over quantity.
- Where to publish: GitHub repo, a clean notebook, a dashboard screenshot, a short LinkedIn post with the one finding.
- Take-home test structure: read the brief twice → list assumptions → ask 3 clarifying questions → data quality first → answer the asked questions before extras → deliverable format exactly as requested → 1-page memo.
- SQL interviews: talk through grain and joins before writing; `GROUP BY`/`HAVING`, self-joins, top-N per group, date logic, `NULL`s. Practice timed sets.
- Case interviews: clarify the metric → structure the tree → state hypotheses → estimate → say how you would validate.
- Behavioural: one story per skill (ambiguity, disagreement, mistake, impact) in STAR form.
- Honest limits: sample size, data quality, confounding — say them before the interviewer asks.

**Practice:** one timed SQL set (45 min, 8 questions); one full mock take-home
on an unfamiliar dataset, delivered as a repo + 1-page memo.

**Output:** portfolio index page + one take-home submission you would be proud
to share.

**Resources (verified)**

| Type | Resource | Notes |
|---|---|---|
| 🧪 | [DataLemur](https://datalemur.com/) | Interview-style SQL, free tier. Timed practice. |
| 🧪 | [HackerRank — SQL](https://www.hackerrank.com/domains/sql) | Graded SQL challenges by topic. |
| 📄 | [REVIEW.md](../REVIEW.md) · [SUBMISSION_TEMPLATE.md](../SUBMISSION_TEMPLATE.md) | The grading rubric used in this repo, and the submission skeleton that mirrors it. |

**Checkpoint:** you can present any one project in 5 minutes: problem, data,
method, number, recommendation, limitation.

---

## 4. Real datasets for your own projects

The sample data shipped with projects 01–05 is synthetic. Replace it with a
real dataset before publishing:

| Dataset | Size | Use for | Link |
|---|---|---|---|
| Online Retail II (UCI) | ~1M rows, UK e-commerce invoices 2009–2011 | sales analysis, RFM, cohorts, returns | [UCI](https://archive.ics.uci.edu/dataset/502/online+retail+ii) |
| Olist Brazilian E-Commerce | ~99k orders, 9 CSVs | SQL joins, funnel, cohort | [Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) |
| Telco Customer Churn | 7,043 rows | churn rate, segments, retention | [Kaggle](https://www.kaggle.com/datasets/blastchar/telco-customer-churn) |
| Bank Marketing (UCI) | 45,211 rows | campaign response, A/B-like comparisons | [UCI](https://archive.ics.uci.edu/dataset/222/bank+marketing) |

## 5. What this roadmap deliberately leaves out

- Machine learning models and deployment — see [machine-learning/](../machine-learning/) and [projects 01–07](../projects/CURRICULUM.md).
- Data engineering (pipelines, cloud warehouses, Spark) — see [data-engineering/](../data-engineering/).
- Advanced Python automation — see the [automation track](../automation/).
- Statistics theory proofs — see [data-science/statistics/](../data-science/statistics/).

## 📬 Contributing

Have a correction, a better exercise, or a real dataset that fits one of the
projects? Get in touch:

- **Youssef Ibrahim Mohamed Soliman**
- 📱 01119834356
- 📧 youssefibrahimelisely@gmail.com
- 💻 https://github.com/Yosef-Ibrahim
