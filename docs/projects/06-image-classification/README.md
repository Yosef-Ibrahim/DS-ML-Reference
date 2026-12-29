# 06 — Image Classification Ladder: MNIST → Fashion-MNIST → CIFAR-10

| | |
|---|---|
| **Task** | Multi-class image classification (three datasets, increasing difficulty) |
| **Target** | Class label 0–9 |
| **Metric** | Test accuracy |
| **Difficulty** | ⭐⭐⭐ |
| **Time** | 1–2 weeks |
| **Stage** | [Deep Learning §6](../../Learning%20Resources/README.md) · after [NumPy](../../Libraries/NumPy/NumPy_Reference.md) |

---

## 0. Tracks, roles & prerequisites

**Tracks:** 🟩 Data Science (●) · 🟥 ML Engineering (●) · 🟦 Data Analysis (○) · 🟨 data-engineering (○)

### Who does what

| Role | Owns in this project | Artifact |
|---|---|---|
| 🟩 **Data scientist** | architecture choices, augmentation strategy, the three-level comparison | learning curves per dataset, accuracy/params/time table |
| 🟥 **ML engineer** | reproducible training runs: seeds, checkpoints, GPU memory, resume | `src/train.py` with `--dataset` flag, `models/*.keras` checkpoints |
| 🟦 **Data analyst** | where the model fails: confusion matrices, the 25-image misclassification grid | `reports/figures/misclassified_*.png`, error-bucket notes |
| 🟨 **Data engineer** (light) | the input pipeline: `tf.data`, batching, caching, no augmented validation | `src/data.py` — the pipeline is the #1 source of silent bugs |

### Study this first

| Prerequisite | Material | Why this project needs it |
|---|---|---|
| Python + NumPy array shapes | [`NumPy_Reference.md`](../../Libraries/NumPy/NumPy_Reference.md) | 90% of CNN bugs are shape bugs |
| Linear algebra: matrix multiplication, convolution as a sum | [`data-science/linear-algebra/`](../../data-science/linear-algebra/README.md) · [§1](../../Learning%20Resources/README.md) | a conv layer is a sliding dot product; `Conv2D` params are k×k×C |
| Calculus: gradients, chain rule | [§1 Calculus](../../Learning%20Resources/README.md) | backprop is the chain rule; you need it to read a learning curve |
| Neural network basics (layers, loss, optimiser) | [§6](../../Learning%20Resources/README.md) · [`Machine Learning and Deep Learning/Sessions/Deep Learning`](../../Machine%20Learning%20and%20Deep%20Learning/Sessions) | start from the ANN session, not from a ResNet implementation |
| Training hygiene: validation split, early stopping, LR schedules | [§5 → MLOps](../../Learning%20Resources/README.md) | without these you will tune on the test set by accident |

---

## 1. Problem

Three datasets, one architecture family, one question: *what changes when the problem gets harder?*

| Step | Dataset | What it teaches |
|---|---|---|
| A | **MNIST** (digits) | A CNN beats 99% in 10 epochs — you learn the mechanics with fast feedback. |
| B | **Fashion-MNIST** (clothing) | Same shapes, harder decision boundaries; augmentation starts to matter. |
| C | **CIFAR-10** (colour objects) | 32×32 RGB, real backgrounds: needs deeper nets, augmentation, normalisation, schedules. |

**Deliverable:** one notebook per dataset, a shared `models.py`, and a comparison report explaining *why* accuracy drops from 99% to 75–90% when the data gets harder (not "the model is worse").

---

## 2. Datasets

### A — MNIST

| | |
|---|---|
| **Source** | [yann.lecun.com/exdb/mnist](https://yann.lecun.com/exdb/mnist/) |
| **Built into Keras** | `tf.keras.datasets.mnist.load_data()` |
| **Size** | 60,000 train + 10,000 test, 28×28 grayscale |
| **Classes** | 10 digits, balanced |

### B — Fashion-MNIST

| | |
|---|---|
| **Source** | [github.com/zalandoresearch/fashion-mnist](https://github.com/zalandoresearch/fashion-mnist) |
| **Built into Keras** | `tf.keras.datasets.fashion_mnist.load_data()` |
| **Size** | 60,000 train + 10,000 test, 28×28 grayscale |
| **Classes** | 10 (T-shirt, Trouser, Pullover, Dress, Coat, Sandal, Shirt, Sneaker, Bag, Ankle boot) |
| **Note** | Labels are noisy in places; Shirt/T-shirt/Pullover are genuinely confusable |

### C — CIFAR-10

| | |
|---|---|
| **Source** | [cs.toronto.edu/~kriz/cifar.html](https://www.cs.toronto.edu/~kriz/cifar.html) |
| **Built into Keras** | `tf.keras.datasets.cifar10.load_data()` |
| **Size** | 50,000 train + 10,000 test, 32×32 RGB |
| **Classes** | 10 (airplane, automobile, bird, cat, deer, dog, frog, horse, ship, truck) |

All three download automatically — no Kaggle account needed.

---

## 3. A → Z Roadmap

### Phase 0 — Setup (1 h)
`tensorflow` (or `torch` — pick one and stay) + `numpy`, `matplotlib`, `scikit-learn`. Confirm GPU availability (`tf.config.list_physical_devices('GPU')`); if none, expect MNIST ≈ 1 min/epoch and CIFAR-10 ≈ 3–10 min/epoch on CPU.

### Phase 1 — Data pipeline (2 h)
- Load, inspect shapes and class balance, plot a 5×5 grid of samples **with labels**.
- Normalise pixel values to `[0,1]` (MNIST/F-MNIST) or use the dataset mean/std (CIFAR-10).
- Build `tf.data.Dataset` with `batch(128).prefetch(AUTOTUNE)`; add `cache()` for the small datasets.
- Reserve a validation split (last 5,000 train images) — **never** touch the 10,000 test images until the end.

### Phase 2 — MNIST (Step A, 1 day)
1. Logistic regression baseline (flatten → Dense(10)) → ~92%.
2. Small MLP (256 → 128) → ~97–98%.
3. `Conv2D(32,3) → MaxPool → Conv2D(64,3) → MaxPool → Flatten → Dense(128) → Dense(10)` → 98.8–99.3%.
4. One or two epochs of augmentation (small rotations/shifts).
5. Confusion matrix — digits 4/9 and 3/5 are the usual confusions.
6. Look at the misclassified images and ask: would *you* get these right?

**Output:** `notebooks/01_mnist.ipynb`, `models/cnn_mnist.keras`, test accuracy in `reports/results.md`.

### Phase 3 — Fashion-MNIST (Step B, 2 days)
1. Reuse the MNIST CNN unchanged → measure the drop (usually 91–93%).
2. Add `RandomFlip`, `RandomRotation(0.05)`, `RandomZoom(0.1)` → +1–2%.
3. Add BatchNorm and a slightly deeper block → 93–94%.
4. Confusion matrix: the Shirt/T-shirt/Pullover triangle is the story.
5. Optional: t-SNE of the penultimate layer, coloured by class.

### Phase 4 — CIFAR-10 (Step C, 3–5 days)
1. Same small CNN → ~70–75%. Note how far that is from MNIST.
2. Add: BatchNorm after every conv, dropout, `RandomFlip`, `RandomCrop(32, padding=4)`, `RandomRotation(15)`.
3. Use a ResNet-style block ("shortcut connections") or a small VGG — 88–91% with augmentation.
4. Learning-rate schedule (`ReduceLROnPlateau` or cosine decay), `EarlyStopping(patience=10)`, `ModelCheckpoint(best val_accuracy)`.
5. Plot train vs val curves: the classic overfit gap appears here for the first time.
6. Optional stretch: fine-tune a pretrained backbone (transfer learning) → 95%+, and discuss why that is *not* comparable to training from scratch.

### Phase 5 — Compare (2 h)
One table (dataset × model × params × test accuracy × training time) and one paragraph per dataset answering: what made the difference — depth, augmentation, or normalisation?

### Phase 6 — Report
`reports/results.md` with the table, the learning curves, and the misclassification grids.

---

## 4. Evaluation protocol

- **Metric:** top-1 test accuracy on the official 10,000-image test split.
- **Split:** 45k train / 5k validation (from the official train set) / 10k test.
- **Rules:** the test set is scored **once** per final model. Any tuning on test accuracy invalidates the number.
- **Reproducibility:** fixed seed, `model.summary()` (parameter count) recorded, epochs and batch size in the report.
- **Comparability:** state whether you trained from scratch or fine-tuned a pretrained model. These are different leagues.

---

## 5. Reference results — what other people got

### MNIST

| Approach | Accuracy | Source |
|---|---|---|
| Simple CNN with BatchNorm | **99.22%** | [Lee & Rhee, 2024](https://journal.kci.go.kr/jksci/archive/articleView?artiId=ART003120902) |
| LeNet-5 (1998) | **99.05%** (0.95% error) | [Yann LeCun's results table](https://yann.lecun.com/exdb/mnist) |
| Capsule Network (CapsNet) | **99.75%** (0.25% error) | [Sabour, Frosst & Hinton](https://arxiv.org/pdf/1710.09829) |
| Ensemble of simple CNNs | **up to 99.91%** | [arXiv 2008.10400](https://arxiv.org/html/2008.10400v2) |

### Fashion-MNIST

| Approach | Accuracy | Source |
|---|---|---|
| CNN tutorial baseline | **just over 90%** | [TensorFlow blog tutorial](https://blog.tensorflow.org/2018/04/fashion-mnist-with-tfkeras.html) |
| 2-conv CNN | **93.4%** | [Official benchmark table](https://github.com/zalandoresearch/fashion-mnist) |
| CNN-3-128 + augmentation | **99.65%** *(paper claim, not an independent leaderboard)* | [MDPI 2024](https://www.mdpi.com/2227-7390/12/20/3174) |

### CIFAR-10

| Approach | Accuracy | Source |
|---|---|---|
| ResNet-20 | **91.25%** (8.75% error) | [He et al., ResNet paper](https://arxiv.org/html/1512.03385) |
| ResNet-110 | **93.57%** (6.43% error) | same |
| ViT-H/14 (large-scale pretraining) | **99.50%** | [Papers With Code leaderboard](https://paperswithcode.com/sota/image-classification-on-cifar-10) |

---

## 6. Where you should land

| Dataset | First attempt | Good | Strong | What "strong" requires |
|---|---|---|---|---|
| MNIST | 98.5% | 99.0–99.2% | 99.3%+ | 3-conv CNN, augmentation, 10–15 epochs |
| Fashion-MNIST | 90–91% | 92–93.5% | 94%+ | augmentation + BatchNorm |
| CIFAR-10 | 70–75% | 85–89% | 91–93% | ResNet blocks, crop/flip, LR schedule |

Do **not** compare your scratch-trained CIFAR CNN to a 99.5% pretrained ViT. Compare like with like — that's the whole point of the table.

---

## 7. Deliverables

- [ ] `notebooks/01_mnist.ipynb`, `02_fashion_mnist.ipynb`, `03_cifar10.ipynb`
- [ ] `src/models.py` — one factory function per architecture
- [ ] `src/train.py` — dataset name as an argument, seeds fixed
- [ ] Learning curves for the final model of each dataset
- [ ] Confusion matrix + 25 misclassified examples per dataset
- [ ] `reports/results.md` comparison table with parameter counts and train times
- [ ] Written answer: "why does accuracy drop from 99% to 90% between MNIST and CIFAR-10?"

## 8. Common mistakes

1. Normalising with `x / 255.0` but forgetting to do it identically at inference.
2. Tuning on the test set (very easy to do accidentally with 20 epochs × 5 runs).
3. Comparing a fine-tuned pretrained model to a from-scratch CNN.
4. No `validation_data` → you cannot see overfitting.
5. Augmenting the validation/test sets.
6. Blaming the architecture when the data pipeline (no shuffle, wrong reshape) is the bug.
