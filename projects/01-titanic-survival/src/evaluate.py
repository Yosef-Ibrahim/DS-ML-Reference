"""Evaluate the saved model on a fresh held-out split.

Usage:
    python src/evaluate.py
"""
from pathlib import Path

import pickle
import pandas as pd
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split

from data import load
from features import add_features

ROOT = Path(__file__).resolve().parents[1]


def main():
    df = add_features(load())
    X = df.drop(columns=["survived"])
    y = df["survived"]
    _, Xte, _, yte = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42
    )
    with open(ROOT / "models" / "titanic.pkl", "rb") as fh:
        model = pickle.load(fh)
    pred = model.predict(Xte)
    print("Confusion matrix (rows=true, cols=pred):")
    print(confusion_matrix(yte, pred))
    print()
    print(classification_report(yte, pred, digits=3))


if __name__ == "__main__":
    main()
