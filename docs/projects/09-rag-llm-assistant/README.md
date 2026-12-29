# 09 — RAG LLM Assistant ("Ask My Docs")

| | |
|---|---|
| **Task** | Retrieval-Augmented Generation |
| **Target** | Grounded answers over a document corpus |
| **Metric** | RAGAS: faithfulness, answer relevancy, context precision, context recall |
| **Difficulty** | ⭐⭐⭐⭐ |
| **Time** | 1–2 weeks |
| **Stage** | [GenAI §7](../../Learning%20Resources/README.md) · after [project 07](../07-imdb-sentiment/README.md) |

---

## 0. Tracks, roles & prerequisites

**Tracks:** 🟪 GenAI (●) · 🟨 data-engineering (●) · 🟩 Data Science (●) · 🟥 ML Engineering (●) · 🟦 Data Analysis (○)

### Who does what

| Role | Owns in this project | Artifact |
|---|---|---|
| 🟨 **Data engineer** | ingestion: markdown-aware splitting, metadata, dedupe, `chunks.jsonl` | `src/ingest.py` + chunks stats (docs, chunks, avg length) |
| 🟪 **GenAI engineer** | embeddings, index, hybrid retrieval, the prompt contract + refusal rule | `src/retrieve.py`, `src/answer.py`, prompt template in the README |
| 🟩 **Data scientist** | the eval set (40–60 Q + gold source), RAGAS scoring, per-change deltas | `eval/questions.jsonl`, `reports/baseline.md`, `reports/improvements.md` |
| 🟦 **Data analyst** | failure buckets with counts (retrieval miss / ignored context / hallucination / uncited) | `reports/failure_buckets.md` |
| 🟥 **ML engineer** | `POST /ask` with latency + logging, no key in the client | API route, p95 latency, request log (no personal data) |

### Study this first

| Prerequisite | Material | Why this project needs it |
|---|---|---|
| Python + HTTP/JSON (requests, status codes) | [§2](../../Learning%20Resources/README.md) · [§10 → FastAPI](../../Learning%20Resources/README.md) | you are building a client/server boundary around a model |
| Embeddings and vector similarity | [§6](../../Learning%20Resources/README.md) · [project 07](../07-imdb-sentiment/README.md) | retrieval is cosine similarity over embedded chunks; the concept comes from NLP |
| How LLMs actually generate (tokens, context window, temperature) | [§7 → How does ChatGPT work?](../../Learning%20Resources/README.md) | you cannot debug grounding without knowing what the model can see |
| Evaluation thinking: metrics, gold labels, failure buckets | [§1 applied statistics](../../Learning%20Resources/README.md) | RAGAS is only meaningful against a fixed eval set you built |
| Git hygiene for secrets + container basics | [§3](../../Learning%20Resources/README.md) · [§9](../../Learning%20Resources/README.md) | an API key in a commit is the most common RAG project failure |

---

## 1. Problem

Build an assistant that answers questions about a document collection **using only those documents**, and can say "I don't know" when the answer is not there.

Use this repo as the corpus — it is genuine material you know well, so you can judge whether an answer is grounded or hallucinated. (That is the whole point: RAG quality is judged on answers you can verify.)

The project has four separable parts, and most beginners only build the first:

| Part | What it decides |
|---|---|
| 1. Ingestion | chunking strategy, metadata, deduplication |
| 2. Retrieval | embeddings, vector store, top-k, reranking |
| 3. Generation | prompt design, citation, refusal behaviour |
| 4. **Evaluation** | numbers that tell you which part to fix |

**Deliverable:** a working CLI/API assistant + an evaluation report with RAGAS scores, before and after at least two specific improvements.

---

## 2. Datasets / Corpus

| | |
|---|---|
| **Primary corpus (recommended)** | This repo: [`Learning Resources/README.md`](../../Learning%20Resources/README.md), [`data-engineering/`](../../data-engineering/Data_Engineering_Roadmap.md), [`Libraries/*/**_Reference.md`](https://github.com/Yosef-Ibrahim/DS-ML-Reference/tree/main/Libraries), [`Data analysis using python/Guides/`](https://github.com/Yosef-Ibrahim/DS-ML-Reference/tree/main/Data%20analysis%20using%20python/Guides) |
| **Benchmark corpus (optional)** | **HotpotQA** — [hotpotqa.github.io](https://hotpotqa.github.io/) · [Hugging Face](https://huggingface.co/datasets/hotpotqa/hotpot_qa) · 113k multi-hop questions **with gold supporting facts**, so retrieval can be scored objectively |
| **Eval set** | 40–60 questions **you write**, with a reference answer and the correct source chunk id for each |
| **Licence** | HotpotQA: CC BY-SA 4.0; this repo: free for learning |

**Why write your own eval set:** there is no standard RAG leaderboard for your documents. 40 questions with gold sources is enough to compare two configurations — and building it teaches you more than the pipeline does.

Eval file (`eval/questions.jsonl`):

```json
{"id": "q01", "question": "Which metric should be primary for the fraud project and why?",
 "reference": "AUPRC, because 99.83% accuracy is achievable by predicting 'legitimate'.",
 "source_doc": "projects/05-credit-card-fraud/README.md"}
```

---

## 3. A → Z Roadmap

### Phase 0 — Decisions to make first (half day)
- **LLM provider.** Use the owner's API key server-side, never in client code. If using the Freebuff/OpenAI-compatible endpoint, keep the key in `.env`.
- **Embeddings.** Local `sentence-transformers` (free, offline) or a hosted embedding model.
- **Vector store.** Start with NumPy + cosine similarity; then Chroma/FAISS for scale.
- Write the decisions and their trade-offs in the README before writing code.

### Phase 1 — Ingestion (1 day)
- Walk the repo for `.md`; split by **heading hierarchy**, not fixed 500-character windows (markdown has structure — use it).
- Chunk size experiment: 256 / 512 / 1024 tokens with 10–20% overlap. Record which won and why.
- Attach metadata: `path`, `heading`, `chunk_index`.
- Deduplicate near-identical chunks (hash of normalised text).
- Persist chunks to `data/chunks.jsonl` so runs are reproducible.

**Output:** `src/ingest.py` + a stats table (docs, chunks, avg length).

### Phase 2 — Retrieval (1 day)
- Embed all chunks, build the index.
- `top_k = 4` baseline; measure **recall@k** on your eval set (is the gold source doc in the retrieved set?).
- Add a **hybrid** retriever (BM25 + embeddings) — markdown keyword queries improve a lot.
- Optional reranker (`cross-encoder/ms-marco-MiniLM-L-6-v2`) → usually +5–10% precision.

**Output:** `src/retrieve.py` + recall@4 / recall@10 numbers.

### Phase 3 — Generation (1 day)
Prompt contract:
```
Answer using ONLY the context below.
Cite the file path for every claim, like [path/to/file.md].
If the context does not contain the answer, say "The documents don't cover this."
```
- `temperature=0` for evaluation runs (reproducibility).
- Return the sources alongside the answer — always.

**Output:** `src/answer.py` with a `answer(question) -> {text, sources, contexts}` interface.

### Phase 4 — Baseline evaluation (1 day)
Score 40 questions with RAGAS: **faithfulness**, **answer relevancy**, **context precision**, **context recall**. Record per-question scores, not just the mean — the failures are the useful part.

### Phase 5 — Improve, one change at a time (2–3 days)
Run the same eval after each change; keep a table:
1. chunk size 512 → 256
2. add overlap
3. add BM25 hybrid
4. add reranker
5. rewrite the prompt with a refusal rule
6. increase top_k 4 → 8

Report each delta. If a change does not move the numbers, say so — that is a finding.

### Phase 6 — Failure analysis (1 day)
Bucket the failures:
- retrieval missed the source (fix chunking/embeddings)
- retrieved but ignored (fix prompt)
- answered despite missing context (fix refusal rule)
- correct but uncited (fix prompt format)
- unanswerable question handled badly

Each bucket points at a different component — this table is the most valuable artifact in the project.

### Phase 7 — Ship (1 day)
- CLI: `python ask.py "how do I pick a chart?"`.
- Optional API: `POST /ask` → `{answer, sources, latency_ms}` (feeds [project 10](../10-ship-it-deployment/README.md)).
- Log every query + retrieved ids + latency to a local file for inspection.

---

## 4. Evaluation protocol

- **Metrics** (RAGAS, each 0–1, higher better):

| Metric | Question it answers | What a low score means |
|---|---|---|
| **Faithfulness** | Is every claim supported by the retrieved context? | Hallucination / prompt too loose |
| **Answer relevancy** | Does the answer address the question asked? | Evasive or padded answers |
| **Context precision** | Are the relevant chunks ranked at the top? | Retriever ranking problem |
| **Context recall** | Was the needed information retrieved at all? | Chunking / embedding / top-k problem |

- **Also report:** retrieval **recall@k** (objective, no LLM judge), refusal correctness on 10 unanswerable questions, and p95 latency.
- **Rules:** fixed eval set, fixed `temperature=0`, same judge model for every comparison. LLM-as-judge scores drift — record the model and date.
- **Never** compare your RAGAS numbers to another application's numbers as if they were a benchmark (see §5).

---

## 5. Reference results — what other people report

| Setup | Reported scores | Source |
|---|---|---|
| IBM's 20-question Amnesty QA RAG evaluation | faithfulness **0.6000**, answer relevancy **0.6917**, context precision **0.9444**, context recall **0.8333** | [IBM Ragas tutorial](https://www.ibm.com/think/tutorials/evaluate-rag-pipeline-using-ragas-in-python-with-watsonx) |
| Metric definitions & 0–1 interpretation | "no standard RAG benchmark score range applies across applications" | [Ragas metrics docs](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/) |
| Benchmark corpus with gold supporting facts | 113k multi-hop questions | [HotpotQA](https://hotpotqa.github.io/) |

**Read this carefully:** those IBM numbers are *one evaluation on one corpus*. High context precision (0.94) with lower faithfulness (0.60) is a very common and instructive pattern: retrieval found the right text, the generator still drifted. Your own baseline will probably look similar — which is the lesson.

---

## 6. Where you should land

| Component | Weak | Reasonable | Strong |
|---|---|---|---|
| Retrieval recall@4 | < 0.6 | 0.75–0.85 | 0.9+ |
| Faithfulness | < 0.6 | 0.7–0.8 | 0.85+ |
| Answer relevancy | < 0.65 | 0.7–0.8 | 0.85+ |
| Context precision | < 0.6 | 0.7–0.85 | 0.9+ |
| Context recall | < 0.6 | 0.7–0.85 | 0.9+ |
| p95 latency | > 8 s | 2–5 s | < 2 s |

Report your numbers **with the corpus size and eval-set size** next to them; a 40-question eval on 60 chunks is not comparable to a 500-question eval on 50k chunks.

---

## 7. Deliverables

- [ ] `src/ingest.py`, `src/retrieve.py`, `src/answer.py`, `ask.py`
- [ ] `data/chunks.jsonl` + ingestion stats
- [ ] `eval/questions.jsonl` (40–60 questions, gold source per question)
- [ ] `reports/baseline.md` and `reports/improvements.md` (delta per change)
- [ ] Failure-bucket table with counts
- [ ] Refusal behaviour demonstrated on 10 unanswerable questions
- [ ] README: architecture diagram (ingest → embed → retrieve → generate), decisions, limitations

## 8. Common mistakes

1. Fixed-size character chunking on markdown → cuts tables and headings in half.
2. No eval set → "it looks good" is not a result.
3. Raising `top_k` instead of fixing chunking (more noise, lower precision).
4. Comparing your RAGAS scores to another app's numbers as if they were a benchmark.
5. Putting an API key in the frontend or committing `.env`.
6. Letting the model answer when retrieval found nothing — test unanswerable questions explicitly.
7. Changing three things at once, then not knowing which one helped.
