# Results - 01 Titanic Survival

Metric: **accuracy** (classification).
Validation: stratified 5-fold CV on all 891 rows; final model also scored on a held-out 20% split.

## Cross-validation (5-fold, mean +/- std)

| Model | CV accuracy |
|---|---|
| Dummy (most frequent) | 0.6162 +/- 0.0023 |
| Logistic regression | 0.8081 +/- 0.0220 |
| Random forest | 0.8283 +/- 0.0174 |

## Held-out test (20%, single split)

- Random forest test accuracy: **0.7933**

## Top features (random forest)

| Feature | Importance |
|---|---|
| cat__sex_male | 0.2338 |
| cat__sex_female | 0.2155 |
| num__fare | 0.1384 |
| num__age | 0.1204 |
| cat__pclass_3 | 0.0751 |
| num__family_size | 0.0508 |
| cat__pclass_1 | 0.0461 |
| num__sibsp | 0.0267 |

## Where this lands (see project README section 6)

- Bands (see project README section 6): first honest 0.76-0.78, good 0.79-0.81, competitive (honest) 0.82-0.83, suspicious >0.85.
- This run: CV 0.8283 (competitive band), holdout 0.7933 (good band).

## Reproduce

```bash
cd projects/01-titanic-survival
pip install -r requirements.txt
python src/train.py
```

Seed: 42. Model saved to models/titanic.pkl (gitignored).
