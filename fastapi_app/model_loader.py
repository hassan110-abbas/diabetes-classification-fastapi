from pathlib import Path
import joblib

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "random_forest.joblib"
SCALER_PATH = ROOT / "models" / "scaler.joblib"
MODEL_NAME = "random_forest"

def load_artifacts():
    missing = [str(p.relative_to(ROOT)) for p in (MODEL_PATH, SCALER_PATH) if not p.exists()]
    if missing:
        raise FileNotFoundError("Missing Assignment 1 artifacts: " + ", ".join(missing) + ". Run dvc pull and python train_model.py.")
    return joblib.load(MODEL_PATH), joblib.load(SCALER_PATH)
