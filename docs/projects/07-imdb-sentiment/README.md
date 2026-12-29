# 07 — IMDB Movie Review Sentiment

| | |
|---|---|
| **Task** | Binary text classification |
| **Target** | Positive / negative review |
| **Metric** | Test accuracy (plus F1) |
| **Difficulty** | ⭐⭐⭐ |
| **Time** | 1 week |
| **Stage** | [DL §6](../../Learning%20Resources/README.md) · [GenAI §7](../../Learning%20Resources/README.md) |

---

## 0. Tracks, roles & prerequisites

**Tracks:** 🟩 Data Science (●) · 🟥 ML Engineering (●) · 🟪 GenAI (○) · 🟦 Data Analysis (○)

### Who does what

| Role | Owns in this project | Artifact |
|---|---|---|
| 🟩 **Data scientist** | the three-level experiment (pooling → LSTM/CNN → BERT), identical splits | comparison table: accuracy, F1, params, training time |
| 🟦 **Data analyst** | hand-tagging 30 errors into buckets (negation, sarcasm, mixed, summary-only) | `reports/error_buckets.md` with counts |
| 🟥 **ML engineer** | tokenizer + model saved as one artifact, `maxlen` fixed in config, serving-ready | `models/sentiment/` + `config.json` |
| 🟪 **GenAI engineer** (light) | embedding-based retrieval of similar reviews; a zero-shot prompt baseline to compare against fine-tuning | short note: fine-tuned vs prompted accuracy |

### Study this first

| Prerequisite | Material | Why this project needs it |
|---|---|---|
| Python, lists/dicts, file I/O | [§2](../../Learning%20Resources/README.md) | decoding the Keras `word_index` is fiddly index work |
| Embeddings, RNN/LSTM, attention | [§6](../../Learning%20Resources/README.md) · [Coursat.ai NLP 2020](../../Learning%20Resources/README.md) | level 2 and level 3 are exactly these three ideas |
| Tokenisation (WordPiece), padding/truncation | [§7](../../Learning%20Resources/README.md) | `truncating="pre"` vs `"post"` measurably changes accuracy here |
| Metrics with a fixed test split, F1 vs accuracy | [§1 applied statistics](../../Learning%20Resources/README.md) | the benchmark only means something on the official 25k/25k split |
| GPU/CUDA basics if fine-tuning BERT | [§6](../../Learning%20Resources/README.md) | 2–3 epochs on CPU is a day; DistilBERT is the fallback |

---

## 1. Problem

Classify 50,000 movie reviews as positive or negative.

This is the NLP equivalent of the image ladder: the same task, three levels of machinery, and a large, well-documented gap between them.

| Level | Model | Expected accuracy |
|---|---|---|
| 1 | Embedding + GlobalAveragePooling | ~85–86% |
| 2 | Embedding + LSTM/GRU (or CNN over text) | ~88–90% |
| 3 | Fine-tuned BERT | ~94–95% |

**Deliverable:** all three levels on the same split, plus an error analysis answering: *what do the remaining mistakes have in common?* (negation, sarcasm, mixed reviews, long reviews).

---

## 2. Dataset

| | |
|---|---|
| **Source (original)** | [Stanford Large Movie Review Dataset](https://ai.stanford.edu/~amaas/data/sentiment/) — `aclImdb_v1.tar.gz` |
| **Source (convenience)** | `tf.keras.datasets.imdb.load_data(num_words=10000)` — already integer-encoded |
| **Source (Hugging Face)** | [`imdb` dataset](https://huggingface.co/datasets/imdb) — for the BERT level |
| **Size** | 25,000 train + 25,000 test reviews; balanced classes |
| **Length** | avg ~230 words, up to 2,500+ |
| **Licence** | Research/educational use (Maas et al., 2011) |

⚠️ **Split rule:** use the official 25k/25k split. Never re-split randomly — this dataset's test set is the standard benchmark, and re-splitting makes your number incomparable to every published result.

---

## 3. A → Z Roadmap

### Phase 0 — Setup (1 h)
`tensorflow` + `datasets` + `transformers` (for level 3). GPU strongly recommended for BERT; levels 1–2 train on CPU.

### Phase 1 — Look at the text (2 h)
- Decode `keras.datasets.imdb` integers back to words (the `get_word_index()` offset trick: `index - 3`).
- Compute review-length distribution; decide `maxlen` (256 or 512 covers most reviews).
- Read 10 positive and 10 negative reviews yourself. Note the tells (explicit praise/complaint, ratings embedded in text).
- Check for **rating leakage**: reviews often contain "10/10" or "1 out of 10".

**Output:** `notebooks/01_eda.ipynb`.

### Phase 2 — Preprocessing (half day)
- Level 1–2: pad/truncate to `maxlen=256`, vocabulary 10k (or 20k).
- Level 3: WordPiece tokenizer, `truncation=True, padding="max_length", max_length=256`.
- Keep a `text` version of the data for error analysis — never analyse only integer IDs.

### Phase 3 — Level 1 baseline (1 day)
```
Embedding(10000, 16) → GlobalAveragePooling1D → Dense(16, relu) → Dense(1, sigmoid)
```
- `binary_crossentropy`, `Adam(1e-3)`, early stopping on `val_loss`.
- Expect **~85–86%**. Also train a TF-IDF + LogisticRegression baseline in scikit-learn — it is fast and often hits ~88%, which surprises people.

### Phase 4 — Level 2 recurrent/conv (2 days)
- `Embedding → Bidirectional(LSTM(64)) → Dense` ; or `Embedding → Conv1D(128,5) → GlobalMaxPool → Dense`.
- Add dropout, gradient clipping, and `ReduceLROnPlateau`.
- Compare LSTM vs GRU vs Conv1D on identical splits — this is a real experiment, not a demo.
- Expect **88–90%**; anything above 92% at this level deserves a leakage check.

### Phase 5 — Level 3 transformer (2–3 days)
- `distilbert-base-uncased` or `bert-base-uncased` via `Trainer` or a manual PyTorch loop.
- 2–3 epochs, `lr=2e-5`, batch 16, warmup 10%.
- Expect **~93–95%**; the reported BERT-FiT result is 94.60%.
- Record training time and GPU memory next to the accuracy — the honest comparison includes cost.

### Phase 6 — Error analysis (1 day — the valuable part)
- Collect the ~5–10% misclassified test reviews (all three levels).
- Tag 30 of them by hand into buckets: negation ("not bad at all"), sarcasm, mixed opinion, plot summary with no verdict, extremely short review.
- Report the bucket counts. This is what separates a portfolio project from a tutorial.

### Phase 7 — Report
`reports/results.md`: the three-level table with accuracy, F1, params, training time; the error buckets; and one paragraph on what you would try next (e.g. long-document handling, class-weighted loss, domain pretraining).

---

## 4. Evaluation protocol

- **Metric:** accuracy (standard for this benchmark) + F1 (identical here because classes are balanced) + a confusion matrix.
- **Split:** official 25k/25k. Validation = 2,000 held out from train for early stopping; the 25k test is scored once.
- **Leakage traps:** rating text inside reviews ("8/10") — check whether removing digits changes accuracy; re-splitting the data; using the test set for early stopping; `maxlen` truncation that cuts off the verdict sentence (reviews often conclude at the end — try `truncating="pre"` vs `"post"` and report the difference).

---

## 5. Reference results — what other people got

| Approach | Test accuracy | Notes | Source |
|---|---|---|---|
| Embedding + GlobalAveragePooling | **85.74%** | TensorFlow's own tutorial model | [TensorFlow: Basic text classification](https://www.tensorflow.org/tutorials/keras/text_classification) |
| Embedding + LSTM (one run) | **80.91%** | this run degrades with more training — an example, not a ceiling | [SHAP Keras LSTM example](https://shap.readthedocs.io/en/latest/example_notebooks/text_examples/sentiment_analysis/Keras%20LSTM%20for%20IMDB%20Sentiment%20Classification.html) |
| Fine-tuned BERT (BERT-FiT) | **94.60%** (5.40% error) | 25k/25k split | [How to Fine-Tune BERT for Text Classification?](https://arxiv.org/html/1905.05583v3) |
| BERT + BiLSTM | **97.67%** | paper claim, protocol-specific — not a harmonised record | [arXiv 2502.20682](https://arxiv.org/html/2502.20682v1) |

---

## 6. Where you should land

| Level | Accuracy | Comment |
|---|---|---|
| Majority class | 50% | floor |
| TF-IDF + Logistic Regression | 87–89% | strong, cheap baseline — always run it |
| Level 1 (Embedding + pooling) | 85–86% | matches the TensorFlow tutorial |
| Level 2 (LSTM/GRU/CNN) | 88–90% | with dropout + early stopping |
| Level 3 (DistilBERT/BERT) | 93–95% | fine-tuned, 2–3 epochs |
| Unrealistic for this setup | > 96% | check for test leakage or a different split |

---

## 7. Deliverables

- [ ] `notebooks/01_eda.ipynb` with decoded text samples and length histogram
- [ ] TF-IDF + LogReg baseline number in the results table
- [ ] Three trained models (or a script that trains each) + saved weights for the best
- [ ] Comparison table: accuracy, F1, parameters, training time
- [ ] 30 hand-tagged errors with bucket counts
- [ ] README with the "what I'd do next" paragraph

## 8. Common mistakes

1. Re-splitting randomly → your number is no longer comparable to any published result.
2. Forgetting the Keras `word_index` offset of 3 when decoding (words shift by 3).
3. Padding to 2,500 tokens "to be safe" → 100× slower, no gain.
4. Using accuracy only on a task where classes are balanced and then claiming F1 adds nothing (say it, don't hide it).
5. Fine-tuning BERT on CPU for a day and concluding transformers are impractical (use DistilBERT or a subset first).
6. Reporting 99% — that usually means the label leaked through review text or the split is wrong.
