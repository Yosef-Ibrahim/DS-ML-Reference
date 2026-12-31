# 📋 REVIEW.md — how a submitted project gets graded

> **📍 You are here:** Home → 📋 Repo files → REVIEW.md  
> **🔙 Before you:** [Projects Curriculum](./projects/CURRICULUM.md)  
> **▶️ Next step:** [SUBMISSION_TEMPLATE.md](./SUBMISSION_TEMPLATE.md)

A submission is graded against **the benchmark bands that already exist in this repo**, not against vibes. Every project file has §5 *Reference results* (what real people scored, with sources) and §6 *Where you should land* (the bands). Those two sections are the scoring anchor.

**A review takes 30–45 minutes.** A reviewer reads the submission's README, opens `reports/results.md`, re-runs at most one command, and fills this rubric.

---

## 1. What a submission must contain

| Required | Why it is required |
|---|---|
| Public repo or a link with read access | A rubric you can't inspect is a claim, not a project |
| `README.md` following [`SUBMISSION_TEMPLATE.md`](./SUBMISSION_TEMPLATE.md) | the reviewer needs the same fields in the same order, every time |
| `reports/results.md` with **one** number per model, on a held-out set | the score is the object under review |
| The exact command to reproduce that number | `python src/train.py --seed 42` or a `Makefile` target |
| Dataset **link**, not the dataset | licences and size — see `projects/CURRICULUM.md` |
| `requirements.txt` or `pyproject.toml` with pinned versions | "works on my machine" is not reproducible |

Missing any of these → the review is returned ungraded, with a pointer to the gap. That is not a rejection; it is the first review result.

---

## 2. The rubric — 100 points

Score each axis 0–3, multiply by the weight. Descriptors are written so a reviewer can point at evidence.

### A. Problem framing & track selection — 10 pts (weight 3.3)

| Score | Descriptor |
|---|---|
| 0 | No stated question, or a question the data cannot answer |
| 1 | Question stated, but "done" is undefined (no deliverable, no metric) |
| 2 | Question, user, metric and deliverable stated; tracks (●/○) named |
| 3 | + the decision the output feeds is named, and the metric is justified against alternatives |

### B. Data handling & contract — 15 pts (weight 5)

| Score | Descriptor |
|---|---|
| 0 | Data loaded ad hoc; no licence, no split, dataset committed to git |
| 1 | Split exists but is untested or random where time-ordering matters |
| 2 | Documented source + licence, one importable `data.py`, documented missing-value policy, correct split type |
| 3 | + documented **grain** and keys, data-quality audit (dupes, chronology, ranges), leakage audit written down |

### C. Reproducibility — 15 pts (weight 5)

| Score | Descriptor |
|---|---|
| 0 | Notebook only, no pinned environment, no seeds |
| 1 | Notebook + a partially documented pipeline; unpinned deps |
| 2 | Pinned `requirements.txt`, fixed seeds, one command reproduces the headline number |
| 3 | + reviewer reproduced the number (or within stated tolerance), and the run time is documented |

### D. Modelling & baseline — 20 pts (weight 6.7)

| Score | Descriptor |
|---|---|
| 0 | No baseline; one model, no validation |
| 1 | Baseline reported but the model is not compared on identical folds |
| 2 | Dummy/linear baseline beaten, `mean ± std` over ≥5 folds, tuning separated from test |
| 3 | + model choice justified by error structure (not just "XGBoost won"), and a second-family model compared |

### E. Metric honesty & benchmark comparison — 15 pts (weight 5)

| Score | Descriptor |
|---|---|
| 0 | Wrong metric for the problem (accuracy on 0.17% positives), or no metric |
| 1 | Right-sounding metric, but computed on training data or a re-split test set |
| 2 | Correct metric on the official/held-out split; compared to the §5 reference table with sources |
| 3 | + explicitly placed in the §6 band, and any gap to the published result is explained |

### F. Interpretation & error analysis — 10 pts (weight 3.3)

| Score | Descriptor |
|---|---|
| 0 | A leaderboard number and nothing else |
| 1 | Feature importance pasted in, no interpretation |
| 2 | Confusion matrix + importances + 10 inspected errors |
| 3 | + errors bucketed with counts, and the buckets point at a concrete next fix |

### G. Engineering & delivery — 10 pts (weight 3.3)

*Use the row that matches the declared tracks.*

| Score | Descriptor — 🟨🟥 ML/delivery track | Descriptor — 🟦🟩 analysis/science track |
|---|---|---|
| 0 | Model only in a notebook | Scripts that must be edited to run |
| 1 | A `predict.py` that works for one file | Importable functions, no CLI |
| 2 | Saved pipeline + validated inputs | `src/` package + CLI or Make target |
| 3 | + tested service / container / latency measured | + tests or a `--check` mode that fails loudly |

### H. Documentation & honesty — 5 pts (weight 1.7)

| Score | Descriptor |
|---|---|
| 0 | No README, or claims unsupported by the numbers |
| 1 | README exists, thin, no limitations |
| 2 | Question → method → result → limitations, with the score stated plainly |
| 3 | + names who the model fails for, what data is missing, and what the next experiment is |

---

## 3. Automatic deductions (applied after scoring)

| Issue | Deduction | Why |
|---|---|---|
| Resampling/encoding fitted **before** the split | −20 | inflates the score; the number is not real |
| Any tuning against the test set or leaderboard feedback | −20 | the reported score is a leak |
| Headline metric that a trivial classifier wins (accuracy at 0.17%, 26.5%) | −15 | measures the class balance, not the model |
| No held-out set at all (CV only, tuned on all of it) | −15 | nothing can be trusted |
| Dataset or model artifacts committed (or `*.zip`/`*.pkl` in git) | −5 | licence/size hygiene |
| Claims a competitor's score without a source | −10 | the repo's benchmark table demands sources |
| "Suspicious" band reached (>0.85 Titanic, >0.95 churn AUC, AUPRC 0.99 fraud) with no leakage audit | review paused | the score is almost certainly label leakage — see the project's §8 |

Scoring is capped at 0, never negative, but a single −20 must be **written in the review body with the line of code or notebook cell** that shows it.

---

## 4. Benchmark-band gate

Every project defines bands in §6. The reviewer states one of:

| Verdict | Condition |
|---|---|
| **Below band** | score under the "first attempt" band → the review must name the single highest-value fix |
| **In band** | score inside "good" or "strong" → graded normally |
| **Competitive** | score inside the "competitive" band with an honest protocol → note it in the summary |
| **Unverified** | number not reproducible → scores C and E cannot exceed 1 |
| **Suspicious** | above the "do not compare to" line without an audit → paused (see deductions) |

*Using Titanic as the example:* 0.79–0.81 with stratified 5-fold is "in band" (B). 0.84 via surname matching is "suspicious" — the §5 row marked *not a normal model* explains why, and the review cites it.

---

## 5. Grade mapping

| Total | Grade | Meaning |
|---|---|---|
| 90–100 | **A — portfolio-grade** | can go in a CV as is; show it in an interview |
| 75–89 | **B — solid** | correct and honest; missing one axis at level 3 |
| 60–74 | **C — works** | the pipeline runs, the protocol has a hole |
| 40–59 | **D — needs work** | learn the prerequisite, then re-submit |
| 0–39 | **E — not yet** | usually missing data handling or a held-out set entirely |

Re-submission is always allowed and is expected. A D that becomes a B after one fix is the point of the rubric.

---

## 6. Review output format

Copy this into the review comment:

```markdown
### Review — <project #> <name>

**Tracks declared:** 🟦 🟩 (claimed) → observed: 🟦 🟩
**Headline number:** 0.812 accuracy (5-fold CV) · band: 0.79–0.81 (in band)
**Reproduced?** yes / no / partly — command: `python src/train.py --seed 42`

| Axis | Score | Weight | Points | Evidence |
|---|---|---|---|---|
| A Framing | 2/3 | 3.3 | 6.7 | README states the decision, but no metric justification |
| B Data | 3/3 | 5 | 15 | `src/data.py`, licence line, grain documented |
| C Repro | 2/3 | 5 | 10 | requirements pinned; I could not reproduce (see note) |
| D Modelling | 2/3 | 6.7 | 13.3 | baseline beaten, 5-fold ±std |
| E Metric | 2/3 | 5 | 10 | compared to §5 with sources |
| F Interpretation | 1/3 | 3.3 | 3.3 | importances only, no errors inspected |
| G Engineering | 2/3 | 3.3 | 6.7 | importable + CLI |
| H Docs | 2/3 | 1.7 | 3.3 | limitations present |

**Deductions:** none
**Total: 68.3 / 100 → C**

**The one fix that matters most:** inspect 10 misclassified passengers and bucket them — your `F` is the only axis below 2, and it is the cheapest to raise.

**What is genuinely good:** the leakage discussion in §4 of your README; most submissions skip it.
```

---

## 7. Reviewer rules

1. **Grade the artifact, not the person.** Every deduction cites a file, line or command output.
2. **Do not rewrite their code.** Point; don't patch. A reviewer who fixes the project has graded themselves.
3. **One "most valuable fix".** More than one turns a review into a lecture and gets ignored.
4. **No public shaming.** Scores go in the thread; harsh numbers without evidence are a moderation issue.
5. **Declare conflicts.** If you mentored the submitter or wrote the benchmark they compare to, hand it to someone else.
6. **Time-box.** 45 minutes. If you needed longer, the submission is not reviewable — say which required artifact was missing.
7. **Anonymous submissions** are graded the same way, but the reviewer must confirm the repo is not a copy: one search for a distinctive string is enough.

---

## 8. Submitting

1. Copy [`SUBMISSION_TEMPLATE.md`](./SUBMISSION_TEMPLATE.md) into your project as `README.md` and fill every field.
2. Make sure `reports/results.md` contains the number you want judged, and the command that produces it.
3. Open an issue titled `[Review] <project #> — <your name>` with the repo link, the project number from [`projects/CURRICULUM.md`](./projects/CURRICULUM.md), and the band you claim.
4. Do not push changes while the review is open; the reviewer grades a commit hash, and you paste that hash in the issue.

Related: [`projects/CURRICULUM.md`](./projects/CURRICULUM.md) (tracks, bands, ship checklist) · [`Learning Resources/README.md`](./Learning%20Resources/README.md) (the prerequisite material a D-grade review will point you to).
