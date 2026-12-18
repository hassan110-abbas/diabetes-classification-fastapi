from contextlib import asynccontextmanager
import pandas as pd
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from .schemas import PatientInput, PredictionResponse
from .model_loader import load_artifacts, MODEL_NAME

@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        app.state.model, app.state.scaler = load_artifacts()
        app.state.model_error = None
    except Exception as exc:
        app.state.model = app.state.scaler = None
        app.state.model_error = str(exc)
    yield

app = FastAPI(title="Diabetes Prediction API", version="1.0.0", lifespan=lifespan)

@app.exception_handler(RequestValidationError)
async def validation_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(status_code=422, content={"detail": exc.errors(), "message": "Invalid request: check required fields, types and allowed ranges."})

@app.get("/")
def root():
    return {"message": "Welcome to the Diabetes Prediction API", "docs": "/docs"}

@app.get("/health")
def health():
    ready = getattr(app.state, "model", None) is not None
    return JSONResponse(status_code=200 if ready else 503, content={"status": "ok" if ready else "model_not_loaded", "model_loaded": ready})

@app.get("/model")
def model_info():
    if getattr(app.state, "model", None) is None:
        raise HTTPException(status_code=503, detail=getattr(app.state, "model_error", "Model artifacts unavailable"))
    return {"model_name": MODEL_NAME, "algorithm": "RandomForestClassifier", "selected_from": "Assignment 1; reported test accuracy 1.0000", "preprocessing": "MinMaxScaler fitted on training data", "input_features": list(app.state.scaler.feature_names_in_), "positive_class": "diabetes (1)"}

@app.post("/predict", response_model=PredictionResponse)
def predict(patient: PatientInput):
    if getattr(app.state, "model", None) is None or getattr(app.state, "scaler", None) is None:
        raise HTTPException(status_code=503, detail="Model artifacts unavailable. Run dvc pull and python train_model.py.")
    try:
        row = pd.DataFrame([patient.model_dump()])
        row = row[list(app.state.scaler.feature_names_in_)]
        pred = int(app.state.model.predict(app.state.scaler.transform(row))[0])
        return PredictionResponse(model_name=MODEL_NAME, prediction=pred, prediction_label="Diabetic" if pred == 1 else "Non-diabetic")
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {type(exc).__name__}")
