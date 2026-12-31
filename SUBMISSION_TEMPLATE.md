# <Project #> — <Project name>

> **📍 You are here:** Home → 📋 Repo files → SUBMISSION_TEMPLATE.md  
> **🔙 Before you:** [REVIEW.md](./REVIEW.md)  
> **▶️ Next step:** copy this file into your project as its `README.md` and fill every field

> Copy this file into your project as `README.md` and fill every field. Delete the guidance quotes when you're done.
> It mirrors [`REVIEW.md`](./REVIEW.md) exactly: a reviewer who cannot find a field here cannot grade that axis.

---

## 0. Submission block

| Field | Your answer |
|---|---|
| **Project number & name** | e.g. `04 — Telco Customer Churn` |
| **Tracks I claim** | 🟦 Data Analysis · 🟩 Data Science · 🟨 data-engineering · 🟥 ML Engineering · 🟪 GenAI *(bold the primary one)* |
| **Repo / commit** | `<url>` @ `<commit hash>` |
| **Dataset + link** | name · `<url>` · licence |
| **Headline metric** | metric name · value · split it was measured on |
| **Benchmark I compare to** | the §5 row you are matching, with its source link |
| **Band I claim (§6)** | below band / in band / competitive |
| **Reproduce with** | `python src/train.py --seed 42` (must be copy-pasteable) |
| **Time spent** | optional — helps reviewers calibrate |

---

## 1. Problem & decision

> Two paragraphs maximum.

- **Question:** what am I predicting or measuring, for whom?
- **Decision it feeds:** who acts on the output, and what changes if the model is wrong?
- **Done means:** the deliverable, the metric, and the threshold I chose.

**Metric justification:** why this metric rather than the obvious alternative (e.g. AUPRC not accuracy at 0.17% positives; RMSE in log space because the target is skewed).

---

## 2. Data

| | |
|---|---|
| **Source & licence** | `<url>` — licence name |
| **Size** | rows × columns |
| **Grain** | one row per … |
| **Target** | column, class balance / distribution |
| **Missing values** | columns, %, and the policy for each (median / "none" / indicator) |
| **Split** | e.g. stratified 80/20 + 5-fold CV; or time-based: train hours 0–24, test 24–48 |
| **Leakage audit** | what I checked: fit-on-test, target encoding outside folds, time ordering, ID columns |

---

## 3. Method

- **Features:** list the engineered ones with one-line reasons (`TotalSF = …`, `house_age = …`).
- **Baseline(s):** dummy/mean/linear — with the number.
- **Models compared:** and on *identical* folds.
- **Tuning:** what was searched, on which split.
- **Final model:** why this one, in one sentence.

---

## 4. Results

| Model | Metric (say which) | CV mean ± std | Held-out | Notes |
|---|---|---|---|---|
| Baseline (dummy) | | | | |
| Baseline (linear/naive) | | | | |
| Model A | | | | |
| Model B | | | | |
| **Final** | | | | |

**Benchmark comparison**

| | Value | Source |
|---|---|---|
| My score | | this repo |
| Published reference | | `<url>` |
| Gap | | — |
| Why the gap exists | | e.g. "no target encoding; 1,460 rows caps the ensemble gains" |

**Where I land in §6:** below / in / competitive band, and what that implies.

---

## 5. Interpretation & error analysis

- **Top features / coefficients / SHAP:** with one line of meaning each.
- **Confusion matrix** (classification) or **residual plot** (regression) — embed the figure.
- **10 errors I inspected** and what they have in common:

| # | Example | Why the model missed it |
|---|---|---|
| 1 | | |

- **Error buckets:** negation · sarcasm · mixed label · rare segment · label noise (use your own).

---

## 6. Delivery

> Keep the block that matches your tracks; delete the other.

**🟦🟩 Analysis / science track**

- [ ] `src/` importable (`data.py`, `features.py`, `train.py`, `evaluate.py`)
- [ ] `make train` / `python src/train.py` reproduces §4
- [ ] `reports/results.md` + `reports/figures/`
- [ ] `requirements.txt` pinned

**🟨🟥 ML engineering track**

- [ ] Saved pipeline `models/<name>.joblib`
- [ ] API or CLI with validated inputs (`POST /predict` → class + probability)
- [ ] `/health`, model version in the response
- [ ] Tests: golden-set regression + rejected bad payload
- [ ] Container builds; image size and p95 latency measured
- [ ] Structured logs without personal data

**🟪 GenAI track**

- [ ] Ingestion with metadata + dedupe; `chunks.jsonl`
- [ ] Retrieval measured (recall@k), not assumed
- [ ] Prompt contract with citation + refusal rule
- [ ] Eval set (N questions, gold source per question)
- [ ] RAGAS report + failure buckets

---

## 7. Limitations & next step

- **Who this fails for:** the segment, geography, or input range where the output is unreliable.
- **What data is missing** that would most improve it.
- **Next experiment:** one concrete thing, with the metric it should move.
- **Known weaknesses I did not fix:** be explicit — a named weakness is not a deduction, a hidden one is.

---

## 8. Role artifacts (multi-track)

> `projects/CURRICULUM.md` requires at least two. Name the files.

| Role | Artifact in this repo |
|---|---|
| 🟦 Data analyst | e.g. `notebooks/01_eda.ipynb`, `reports/memo.md` |
| 🟩 Data scientist | e.g. `reports/results.md`, `src/features.py` |
| 🟨 Data engineer | e.g. `schema.sql`, `src/data.py` |
| 🟥 ML engineer | e.g. `app/main.py`, `Dockerfile`, `tests/` |
| 🟪 GenAI engineer | e.g. `src/retrieve.py`, `eval/questions.jsonl` |

---

## 9. What I want judged

> One or two lines. Be specific: "whether my CV protocol is honest" beats "any feedback".

- …
- …
