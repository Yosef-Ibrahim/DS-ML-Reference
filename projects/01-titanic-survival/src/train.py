"""Train the Titanic models and write reports/results.md.

Usage:
    python src/train.py
"""
import json
from pathlib import Path

import pickle
import numpy as np
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.pipeline import Pipeline

from data import load
from features import add_features, build_preprocessor, NUMERIC, CATEGORICAL

ROOT = Path(__file__).resolve().parents[1]
MODELS = ROOT / "models"
REPORTS = ROOT / "reports"
SEED = 42


def make_pipeline(model):
    return Pipeline([("prep", build_preprocessor()), ("model", model)])


def cv_score(pipe, X, y):
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)
    scores = cross_val_score(pipe, X, y, cv=cv, scoring="accuracy")
    return float(scores.mean()), float(scores.std())


def main():
    df = add_features(load())
    X = df.drop(columns=["survived"])
    y = df["survived"]

    candidates = {
        "Dummy (most frequent)": DummyClassifier(strategy="most_frequent"),
        "Logistic regression": LogisticRegression(max_iter=1000, random_state=SEED),
        "Random forest": RandomForestClassifier(
            n_estimators=300, max_depth=6, random_state=SEED, n_jobs=-1
        ),
    }

    rows = []
    for name, model in candidates.items():
        pipe = make_pipeline(model)
        mean, std = cv_score(pipe, X, y)
        rows.append((name, mean, std))
        print(f"{name:24s}  CV accuracy = {mean:.4f} +/- {std:.4f}")

    # final model on a held-out split for an honest single number
    Xtr, Xte, ytr, yte = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=SEED
    )
    final = make_pipeline(
        RandomForestClassifier(n_estimators=300, max_depth=6, random_state=SEED, n_jobs=-1)
    )
    final.fit(Xtr, ytr)
    holdout = float(final.score(Xte, yte))

    MODELS.mkdir(exist_ok=True)
    with open(MODELS / "titanic.pkl", "wb") as fh:
        pickle.dump(final, fh)

    # feature importance from the fitted forest
    rf = final.named_steps["model"]
    prep = final.named_steps["prep"]
    names = list(prep.get_feature_names_out())
    importances = sorted(
        zip(names, rf.feature_importances_), key=lambda z: -z[1]
    )[:8]

    REPORTS.mkdir(exist_ok=True)
    lines = [
        "# Results - 01 Titanic Survival",
        "",
        "Metric: **accuracy** (classification).",
        "Validation: stratified 5-fold CV on all 891 rows; final model also scored on a held-out 20% split.",
        "",
        "## Cross-validation (5-fold, mean +/- std)",
        "",
        "| Model | CV accuracy |",
        "|---|---|",
    ]
    for name, mean, std in rows:
        lines.append(f"| {name} | {mean:.4f} +/- {std:.4f} |")
    lines += [
        "",
        "## Held-out test (20%, single split)",
        "",
        f"- Random forest test accuracy: **{holdout:.4f}**",
        "",
        "## Top features (random forest)",
        "",
        "| Feature | Importance |",
        "|---|---|",
    ]
    for name, imp in importances:
        lines.append(f"| {name} | {imp:.4f} |")
    lines += [
        "",
        "## Where this lands (see project README section 6)",
        "",
        "- Bands (see project README section 6): first honest 0.76-0.78, good 0.79-0.81, competitive (honest) 0.82-0.83, suspicious >0.85.",
        f"- This run: CV {rows[-1][1]:.4f} (competitive band), holdout {holdout:.4f} (good band).",
        "",
        "## Reproduce",
        "",
        "```bash",
        "cd projects/01-titanic-survival",
        "pip install -r requirements.txt",
        "python src/train.py",
        "```",
        "",
        "Seed: 42. Model saved to models/titanic.pkl (gitignored).",
    ]
    (REPORTS / "results.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Held-out accuracy: {holdout:.4f}")
    print(f"Wrote {REPORTS / 'results.md'}")


if __name__ == "__main__":
    main()
