# Diabetes Classification API — FastAPI

A REST API that serves the best-performing diabetes classification model selected in Assignment 1. Built with FastAPI and Pydantic.

## Assignment 1 model

The selected model is a Random Forest classifier (reported test accuracy: 1.0000). During inference, the saved MinMaxScaler fitted on the training data is applied before prediction. The API expects the Assignment 1 artifacts at `models/random_forest.joblib` and `models/scaler.joblib`.

**Artifact setup:** model binaries are not included in this source upload. Until the artifacts are supplied, `/health` reports HTTP 503 and `/model` and `/predict` return HTTP 503. Retrieve Assignment 1 files with your configured DVC remote (`dvc pull`), then run `python train_model.py` to recreate the selected Random Forest. Ensure `models/scaler.joblib` and `data/smote/train.csv` are available first.

## Project structure

```text
fastapi_app/
  __init__.py
  main.py             # API routes and error handling
  model_loader.py     # Loads model and scaler
  schemas.py          # Pydantic request/response schemas
models/               # Place Assignment 1 model artifacts here
 tests/
  test_api.py         # Endpoint and validation tests
train_model.py        # Rebuild selected model from Assignment 1 data
requirements-api.txt
curl_examples.sh
README.md
```

## Setup

Python 3.10+ recommended.

```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements-api.txt
```

Prepare Assignment 1 artifacts as described above, then start the server:

```bash
uvicorn fastapi_app.main:app --reload
```

Interactive Swagger documentation: http://127.0.0.1:8000/docs

## API endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message and docs link |
| GET | `/health` | API/model readiness status |
| GET | `/model` | Selected model and preprocessing information |
| POST | `/predict` | Predict diabetes class from patient features |

### Prediction input

All 15 fields are required: `age`, `sex`, `bmi`, `systolic_bp`, `diastolic_bp`, `fasting_glucose`, `hba1c`, `fasting_insulin`, `total_cholesterol`, `hdl`, `ldl`, `triglycerides`, `smoker`, `physically_active`, and `family_history_diabetes`. Binary fields must be 0 or 1. Extra fields are rejected. Invalid or missing values return HTTP 422.

Example:

```bash
curl -i -X POST http://127.0.0.1:8000/predict \\
  -H "Content-Type: application/json" \\
  -d '{"age":57,"sex":1,"bmi":25.6,"systolic_bp":118,"diastolic_bp":87,"fasting_glucose":100,"hba1c":4.7,"fasting_insulin":22.1,"total_cholesterol":160,"hdl":51,"ldl":30,"triglycerides":107,"smoker":0,"physically_active":1,"family_history_diabetes":0}'
```

Run all requested curl checks:

```bash
bash curl_examples.sh
```

The script covers the root, health, model metadata, valid prediction, invalid BMI and missing-field requests. These commands are provided as test cases; successful runtime evidence must be captured after starting the API with the model artifacts present.

## Automated tests

```bash
pytest -q
```

Tests cover the root endpoint, health and model availability, valid prediction payload handling, invalid values and missing fields. Model-dependent endpoints can return 503 when the Assignment 1 artifacts are absent.

## Error handling

- HTTP 422: Pydantic validation errors (missing fields, invalid types/ranges, or extra fields).
- HTTP 503: required model/scaler artifacts are unavailable.
- HTTP 500: unexpected prediction/inference failure.

## Limitation

The Assignment 1 dataset is synthetic, and the diabetes label is directly derived from fasting glucose and HbA1c thresholds. The reported perfect Random Forest score reflects this generated-label rule, not clinical predictive ability. This coursework API must not be used for medical decisions.
