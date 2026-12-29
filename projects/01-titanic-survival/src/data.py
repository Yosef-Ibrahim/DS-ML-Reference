"""Load and clean the Titanic dataset.

The CSV is shipped in data/ so the project runs offline. Source:
https://www.kaggle.com/c/titanic (public domain).
"""
from pathlib import Path

import pandas as pd

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "titanic.csv"


def load() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH)
    # keep only the columns we use; drop redundant/leaky ones (alive, who, ...)
    keep = ["survived", "pclass", "sex", "age", "sibsp", "parch", "fare", "embarked"]
    df = df[keep].copy()
    # age: median by (pclass, sex)
    df["age"] = df.groupby(["pclass", "sex"])["age"].transform(
        lambda s: s.fillna(s.median())
    )
    df["age"] = df["age"].fillna(df["age"].median())
    # fare: median
    df["fare"] = df["fare"].fillna(df["fare"].median())
    # embarked: mode
    df["embarked"] = df["embarked"].fillna(df["embarked"].mode()[0])
    df["pclass"] = df["pclass"].astype(str)
    return df
