# 10 — Ship It: FastAPI + Docker

| | |
|---|---|
| **Task** | Turn a trained model into a tested, containerised service |
| **Input** | Your saved pipeline from [01](../01-titanic-survival/README.md), [03](../03-california-housing/README.md), [04](../04-telco-churn/README.md) or [05](../05-credit-card-fraud/README.md) |
| **Metric** | Correctness (predictions match `evaluate.py`), p95 latency, cold-start time |
| **Difficulty** | ⭐⭐⭐ |
| **Time** | 4–6 days |
| **Stage** | [Docker §9](../../Learning%20Resources/README.md) · [Deployment §10](../../Learning%20Resources/README.md) |

---

## 0. Tracks, roles & prerequisites

**Tracks:** 🟥 ML Engineering (●) · 🟨 data-engineering (●) · 🟩 Data Science (○) · 🟦 Data Analysis (○)

### Who does what

| Role | Owns in this project | Artifact |
|---|---|---|
| 🟥 **ML engineer** | the contract: endpoint, schema validation, model loaded once, versioning | `app/main.py`, `app/schemas.py`, `/predict`, `/health`, `/model-info` |
| 🟨 **Data engineer** | pinned environment, `.dockerignore`, image size, the data contract the model expects | `requirements.txt`, `Dockerfile`, documented column contract |
| ✅ **QA / tester** | golden-set regression, bad-payload tests, latency measurement | `tests/` (green), `reports/reference_predictions.csv`, p95 numbers |
| 🧑‍💼 **Stakeholder** | acceptance criteria: what accuracy/latency/availability is "good enough" | `README.md` section with explicit pass conditions |
| 🟩 **Data scientist** (light) | hands over the artifact and explains its input ranges and known failure modes | `models/*.joblib` + limits section |

### Study this first

| Prerequisite | Material | Why this project needs it |
|---|---|---|
| A trained, evaluated model from 01–05 | [Project ladder](../README.md) | there is nothing to serve otherwise |
| HTTP methods, status codes, JSON bodies | [§10 → FastAPI & model serving](../../Learning%20Resources/README.md) | 422 vs 500 is a design decision you must be able to defend |
| FastAPI: routes, Pydantic, lifespan, `TestClient` | [CampusX FastAPI for ML](../../Learning%20Resources/README.md) · [official tutorial](https://fastapi.tiangolo.com/tutorial/) | the whole service is ~80 lines of this |
| Docker: images, layers, `COPY`, `.dockerignore` | [§9](../../Learning%20Resources/README.md) | the difference between a 400 MB and a 1.5 GB image |
| Testing basics (`pytest`), git branches | [§5 → MLOps](../../Learning%20Resources/README.md) · [§3](../../Learning%20Resources/README.md) | a service without a failing test is a demo, not a deliverable |

---

## 1. Problem

A notebook is not a product. This project takes the model you already trust and makes it something another system can call: a typed HTTP API, a schema that rejects bad input, a Docker image that runs anywhere, tests that prove it still works, and a README a stranger can follow.

No new dataset — the "dataset" is your model artifact plus the contract around it. That contract is the deliverable.

**Deliverable:** `POST /predict` returning validated JSON, a `Dockerfile` that builds in < 2 min, and a test suite that catches a broken model file.

---

## 2. Inputs (instead of a dataset)

| | |
|---|---|
| **Model artifact** | `models/*.joblib` (scikit-learn pipeline) or `models/*.onnx` |
| **Reference predictions** | `reports/reference_predictions.csv` — 100 rows scored by your notebook, used as the regression test |
| **Example payloads** | `examples/request.json`, `examples/response.json`, `examples/bad_request.json` |
| **Dependencies** | pinned `requirements.txt` (or `pyproject.toml`) — the container is built from exactly these |

**Rule:** the API must import the **saved pipeline**, not re-implement preprocessing. If the pipeline expects `Pclass` as an int, the API validates that; it never scales features itself.

---

## 3. A → Z Roadmap

### Phase 0 — Contract first (half day)
Write the API spec *before* code:

```http
POST /predict
Content-Type: application/json

{ "Pclass": 3, "Sex": "male", "Age": 22.0, "SibSp": 1,
  "Parch": 0, "Fare": 7.25, "Embarked": "S" }

200 →
{ "prediction": 0, "probability": 0.0871, "model_version": "titanic-1.0.0" }

422 → { "detail": [ { "loc": ["body","Age"], "msg": "value is not a valid float" } ] }
```

Decide: does the endpoint return a class, a probability, or both? (Both — consumers need the score to threshold themselves.)

### Phase 1 — Service skeleton (1 day)
- `app/main.py`: `FastAPI()`, `POST /predict`, `GET /health`, `GET /model-info` (version, training date, metrics from `reports/results.md`).
- Pydantic model with **constraints**, not just types: `Pclass: Literal[1,2,3]`, `Age: float = Field(ge=0, le=120)`, `Sex: Literal["male","female"]`.
- Load the model **once at startup** (lifespan handler), not per request.
- Return both class and calibrated probability; log `latency_ms` and `model_version`.

### Phase 2 — Correctness tests (1 day)
- `pytest` + `TestClient`:
  - `test_health`
  - `test_predict_matches_reference` — the 100 reference rows must reproduce within `1e-6`
  - `test_rejects_bad_payload` — `Pclass=7`, `Age=-3`, missing field → 422
  - `test_unknown_category` — what happens with an unseen `Embarked` value? (API should 422, pipeline should have `handle_unknown="ignore"`)
- Add one integration test that loads the real `models/*.joblib`.

**Output:** `tests/` — all green, `pytest -q` in CI.

### Phase 3 — Containerise (1 day)
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app ./app
COPY models ./models
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```
- `.dockerignore`: `data/`, `notebooks/`, `.venv`, `*.csv`, `.git`.
- Keep the image small (`python:3.11-slim`, no Jupyter); check `docker images` — if it's > 1 GB, you copied the dataset in.
- `docker run -p 8000:8000 churn-api` then `curl localhost:8000/health`.

### Phase 4 — Performance (half day)
- Measure p50/p95 latency over 200 sequential requests and 100 concurrent (`locust` or `httpx` + `asyncio`).
- Measure cold start (container start → first successful `/health`).
- If latency > 100 ms for a tabular model, you are probably reloading the model or the scaler per request.
- Document the numbers — "works on my machine" is not a performance claim.

### Phase 5 — Operability (1 day)
- Structured logs (JSON): timestamp, endpoint, latency, status, `model_version`. **Never** log full payloads with personal data.
- `docker-compose.yml` for the service + a simple UI (Streamlit is fine).
- `Makefile`: `make run`, `make test`, `make build`, `make eval`.
- A 10-line `scripts/smoke_test.sh` that hits `/health`, `/predict`, and a bad payload.

### Phase 6 — Documentation (half day)
README with: what it predicts, `curl` examples, the response schema, how to retrain and bump the version, limits (input ranges, known failure modes), and the measured latency.

### Phase 7 (optional) — Push further
Container registry, a GitHub Actions workflow (test → build → push), or deploy to a cloud container service. Add **only** after Phases 1–6 are done and reproducible locally.

---

## 4. Evaluation protocol

| Check | Pass condition |
|---|---|
| Correctness | 100 reference rows reproduce within `1e-6` |
| Validation | Every bad payload returns 422 with a useful message |
| Health | `/health` returns 200 with `{"status":"ok","model_loaded":true}` |
| Latency | p95 < 100 ms for tabular models on a laptop |
| Cold start | < 10 s from `docker run` to first 200 |
| Image size | < 1 GB (tabular model), and no data files inside |
| Reproducibility | A clean clone + `make build && make run` works from the README alone |

**Real-world benchmark:** well-built tabular inference APIs answer in **5–50 ms** with scikit-learn; anything above 200 ms means per-request deserialisation or a network round-trip you did not intend. These are engineering figures, not a competition — measure yours and report it.

---

## 5. Reference results — what other people report

There is no leaderboard for "an API". The comparable public references are:

| Reference point | Value | Source |
|---|---|---|
| scikit-learn model inference (tabular, in-memory) | sub-10 ms typical | [scikit-learn performance docs](https://scikit-learn.org/stable/computing/performance.html) |
| FastAPI's own benchmark positioning | async framework overhead measured vs Starlette/Uvicorn baselines | [FastAPI benchmarks](https://fastapi.tiangolo.com/benchmarks/) |
| Docker image guidance | slim base images, multi-stage builds to cut size | [Docker: build best practices](https://docs.docker.com/build/building/best-practices/) |
| Serving pattern for ML | load model once at startup, keep endpoint stateless | [scikit-learn model persistence](https://scikit-learn.org/stable/model_persistence.html) |

When you compare, compare **the same model, the same machine, the same payload size** — an XGBoost endpoint and a BERT endpoint are not in the same league, and neither are a laptop and a shared CI runner.

---

## 6. Where you should land

| Level | What you have |
|---|---|
| It runs | `uvicorn app.main:app` and a working `curl` |
| Solid | validation, `/health`, model loaded once, reference tests passing |
| Portfolio-grade | Docker image < 1 GB, `make` targets, measured p95, logs with `model_version`, README with limits |
| Deployed | the same image running behind a real URL with a smoke test in CI |

---

## 7. Deliverables

- [ ] `app/main.py` (endpoints + lifespan model loading) and `app/schemas.py`
- [ ] `tests/` passing locally (`pytest -q`)
- [ ] `Dockerfile` + `.dockerignore` + `docker-compose.yml`
- [ ] `examples/request.json`, `response.json`, `bad_request.json`
- [ ] `reports/reference_predictions.csv` (100 rows from the notebook)
- [ ] `scripts/smoke_test.sh`
- [ ] README: curl examples, latency numbers, input limits, retrain/version instructions
- [ ] `Makefile`: `run`, `test`, `build`, `eval`

## 8. Common mistakes

1. Re-implementing preprocessing in the API → train/serve skew, silent wrong predictions.
2. Loading the model on every request (100× latency).
3. `COPY . .` → the 151 MB dataset ends up in the image.
4. No input validation → a string in `Age` becomes a 500 error (or a silent `NaN` prediction).
5. Logging full payloads containing personal data.
6. Testing only the happy path.
7. Claiming "deployed" without a smoke test on the deployed URL.
8. Retraining and overwriting the model without bumping `model_version` — you can no longer explain a prediction.
