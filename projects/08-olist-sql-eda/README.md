# 08 — Olist Brazilian E-Commerce: SQL + EDA

| | |
|---|---|
| **Task** | Relational analytics — no ML target |
| **Deliverable** | Answer 12 business questions in SQL, then a dashboard + recommendations |
| **Metric** | Correctness of queries against a documented expected result |
| **Difficulty** | ⭐⭐ |
| **Time** | 5–7 days |
| **Stage** | [EDA & SQL §4](../../Learning%20Resources/README.md) · [`SQL_Reference.md`](../../data-engineering/03-sql/SQL_Reference.md) · [`EDA_Methods_Reference.md`](../../Data%20analysis%20using%20python/Guides/EDA_Methods_Reference.md) |

---

## 0. Tracks, roles & prerequisites

**Tracks:** 🟦 Data Analysis (●) · 🟨 data-engineering (●) · no modelling

### Who does what

| Role | Owns in this project | Artifact |
|---|---|---|
| 🟨 **Data engineer** | the schema: keys, types, grain per table, the 9-table load | `schema.sql`, `data_quality_audit.sql` with anomaly counts |
| 🟦 **Data analyst** | the 12 business questions, correct grains, stated time window | `queries/q01…q12.sql`, `reports/answers.csv` |
| 📊 **BI / dashboard owner** | three KPIs, three trends, one filter | Streamlit/Plotly dashboard + screenshots |
| 🧑‍💼 **Stakeholder** | KPI definitions (what counts as "revenue", which months are complete) | one-page memo: 3 findings, 3 recommendations, 1 limitation |

### Study this first

| Prerequisite | Material | Why this project needs it |
|---|---|---|
| SQL: joins, `GROUP BY`/`HAVING`, subqueries | [`SQL_Reference.md`](../../data-engineering/03-sql/SQL_Reference.md) | every one of the 12 questions is a join |
| Window functions: `LAG`, `RANK`, running totals | [`SQL_Reference.md`](../../data-engineering/03-sql/SQL_Reference.md) + [SQL practice §4](../../Learning%20Resources/README.md) | questions 9–11 are impossible without them |
| Data modelling: primary/foreign keys, fact vs dimension | [`Data_Modeling_Databases.md`](../../data-engineering/02-data-modeling-and-databases/Data_Modeling_Databases.md) | joining 9 tables blindly produces row explosions |
| Data lifecycles, ETL, storage | [`DE_Fundamentals.md`](../../data-engineering/01-fundamentals/DE_Fundamentals.md) | explains why 2016 and late-2018 rows must be excluded |
| EDA + chart choice (for the dashboard) | [`EDA_Methods_Reference.md`](../../Data%20analysis%20using%20python/Guides/EDA_Methods_Reference.md) · [`Data_Visualization_Guide.md`](../../Data%20analysis%20using%20python/Guides/Data_Visualization_Guide.md) | the memo is only as good as its two charts |

---

## 1. Problem

Olist is a Brazilian marketplace. You are handed nine related tables from 2016–2018 and asked the questions a marketplace analytics team actually gets asked:

> Which product categories grow? Where do deliveries break down? Does a late delivery cost us a review score? Which sellers are the problem? Are customers coming back?

This is the project that teaches **joins and window functions on real, messy, multi-table data** — the skill that ML projects skip. There is no leaderboard here; the comparison is against *other analysts' published findings*, which you should try to independently reproduce.

**Deliverable:** a SQL file per question, a results table, five charts, and a one-page memo with three recommendations.

---

## 2. Dataset

| | |
|---|---|
| **Source** | [kaggle.com/datasets/olistbr/brazilian-ecommerce](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) |
| **Tables** | 9 CSVs: `orders` (~99k), `order_items` (~112k), `order_payments` (~104k), `order_reviews` (~99k), `customers` (~99k), `sellers` (~3k), `products` (~33k), `geolocation` (~1M), `product_category_name_translation` (71) |
| **Time span** | September 2016 – October 2018 (2016 is sparse; 2018-09/10 are incomplete — a trap) |
| **Keys** | `order_id`, `customer_id`, `product_id`, `seller_id`; `customer_zip_code_prefix` ↔ `geolocation_zip_code_prefix` |
| **Access** | Kaggle download (~45 MB zipped) |
| **Licence** | CC BY-NC-SA 4.0 (Olist, via Kaggle) |

Load into **SQLite** (simplest), **DuckDB** (best for CSV + window functions), or MySQL/Postgres if you are practising that dialect.

```bash
# DuckDB is the fastest path
duckdb olist.duckdb
> CREATE TABLE orders AS SELECT * FROM read_csv_auto('olist_orders_dataset.csv');
> CREATE TABLE order_items AS SELECT * FROM read_csv_auto('olist_order_items_dataset.csv');
# ... repeat for the other 7 tables
```

---

## 3. A → Z Roadmap

### Phase 0 — Schema map (2 h)
Draw the ERD (order → items → products → sellers; order → customer; order → payment/review). Write a `schema.sql` with `CREATE TABLE` statements and documented types. Confirm row counts per table.

**Output:** `schema.sql` + ERD image in `reports/figures/`.

### Phase 1 — Data-quality audit in SQL (half day)
```sql
-- 1. Orders with no items (cancelled/unavailable)
-- 2. Orders with no payment row
-- 3. order_approval > delivered timestamps (impossible chronology)
-- 4. Duplicate review rows per order
-- 5. Products with missing category
-- 6. Orders with a delivery date but status != 'delivered'
```
Document every anomaly with counts. This audit *is* half the portfolio value.

### Phase 2 — The 12 questions (2–3 days)
Write one `.sql` file per question, each with a comment stating the business interpretation of the result.

| # | Question | SQL skill |
|---|---|---|
| 1 | Monthly order volume and revenue (2017-01 → 2018-08 only) | `DATE_TRUNC`, `GROUP BY` |
| 2 | Revenue by product category, with English names | `JOIN` ×3 |
| 3 | Average order value over time | `SUM/COUNT`, window |
| 4 | Delivery time: purchase → approval → carrier → delivered | `DATEDIFF`, multi-column |
| 5 | Late-delivery rate vs the estimated date | `CASE WHEN` |
| 6 | Review score vs delivery lateness | `JOIN` + bucketing |
| 7 | Top 10 sellers by revenue and their late rate | `GROUP BY` + `HAVING` |
| 8 | Repeat-customer rate (customers with ≥2 orders) | self-join / `COUNT(DISTINCT)` |
| 9 | Month-over-month revenue growth | `LAG()` |
| 10 | Category ranking within each month | `RANK() OVER (PARTITION BY …)` |
| 11 | Running revenue total | `SUM() OVER (ORDER BY …)` |
| 12 | Customer distribution by state, with revenue per capita-ish | `JOIN` geom + aggregation |

**Expected results to verify against** (your numbers should be in these ranges — if they are wildly off, the join is wrong):
- Orders: **~99,441**; order items: **~112,650**.
- Delivered orders ≈ **97%** of all orders; unavailable/cancelled ≈ 1–2%.
- **Late deliveries ≈ 6–8%** of delivered orders.
- Mean review score ≈ **4.1/5**; late orders average ≈ **2.5–3.0** — the single strongest finding in this dataset.
- Top category by revenue: **health_beauty / bed_bath_table / sports_leisure** cluster at the top in most public analyses.
- Repeat customers: only **~3–5%** of `customer_id`s order twice (note: `customer_id` is per-order; the *unique* person key is `customer_unique_id` — a classic trap).

### Phase 3 — Python EDA on the SQL results (1 day)
- Export the answer tables to DataFrames (`pd.read_sql`).
- Five charts: monthly revenue, late-rate by month, review score distribution, review score vs delay bucket, top categories.
- Apply the checklist from [`EDA_Methods_Reference.md`](../../Data%20analysis%20using%20python/Guides/EDA_Methods_Reference.md) to the resulting tables (missing, cardinality, correlation).

### Phase 4 — Dashboard (1 day)
Pick one: a Jupyter + Plotly dashboard, Streamlit (`streamlit run app.py`), or Power BI. Three KPIs, three trends, one filter (state or category).

### Phase 5 — Memo (half day)
One page: three findings, three recommendations, one limitation. Example finding: "orders delivered >10 days late average 2.3 stars vs 4.3 on time — delivery is our rating problem, not product quality."

---

## 4. Evaluation protocol

- **Correctness:** every query has an expected row count / value range (see Phase 2). A join that multiplies rows is *the* failure mode — always check `COUNT(*)` before and after a join.
- **Grain discipline:** state the grain of every result table (one row per order? per item? per seller-month?).
- **Time filter:** always exclude 2016 (sparse) and after 2018-08 (incomplete) from trend charts, and say why.
- **Comparability:** published Olist analyses differ because of these filters. When you compare with them, match the window and grain first.

---

## 5. Reference results — what other analysts report

| Finding | Reported value | Source |
|---|---|---|
| Dataset scale | ~99k orders, ~112k items, 9 tables | [Kaggle dataset page](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) |
| Delivery vs satisfaction | late orders score markedly lower (≈2.5–3.0 vs ≈4.2–4.3) | common finding across public Olist notebooks, e.g. [Kaggle analysis](https://www.kaggle.com/code/olistbr/brazilian-ecommerce) *(reproduce it yourself — this is the finding to verify)* |
| Geography concentration | São Paulo state dominates both customers and sellers | public notebooks / [dataset docs](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) |
| Customer retention | very low repeat rate (~3–5%) | derives from `customer_unique_id` counts |

> Olist has no leaderboard, so "comparable work" means **published analyses you can re-derive**. The test of your project: can someone else run your SQL and get the same numbers?

---

## 6. Where you should land

| Level | What it looks like |
|---|---|
| Beginner | 5 queries, no joins across more than 2 tables |
| Competent | all 12 questions, correct grains, documented data-quality audit |
| Strong | + window functions, cohort/retention analysis, dashboard |
| Portfolio-grade | + memo with quantified recommendations and a stated limitation |

---

## 7. Deliverables

- [ ] `schema.sql` + ERD
- [ ] `data_quality_audit.sql` with anomaly counts
- [ ] `queries/q01…q12.sql`, each with a header comment (question, grain, expected range)
- [ ] `reports/answers.csv` or a notebook table per question
- [ ] 5 charts + a dashboard
- [ ] One-page memo with 3 recommendations

## 8. Common mistakes

1. **`customer_id` vs `customer_unique_id`** — using the former for retention gives ~0% repeat rate.
2. Joining `order_items` to `order_payments` directly → row explosion (one order can have many of each). Aggregate first, then join.
3. Including 2016 and post-2018-08 in trend lines → phantom crashes.
4. `geolocation` has ~1M rows with duplicate zip prefixes — aggregate to zip level before joining.
5. Reporting revenue from `order_items.price` without adding `freight_value` (state which one you mean).
6. Counting cancelled orders in delivery-time averages (null timestamps silently drop them).
