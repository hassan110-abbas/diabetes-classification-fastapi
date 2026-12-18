"""Rebuild the selected Assignment 1 Random Forest from DVC outputs."""
from pathlib import Path
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

ROOT = Path(__file__).resolve().parent
data = ROOT / "data" / "smote" / "train.csv"
scaler = ROOT / "models" / "scaler.joblib"
if not data.exists() or not scaler.exists():
    raise SystemExit("Missing data/smote/train.csv or models/scaler.joblib. Run dvc pull or copy these Assignment 1 artifacts.")
df = pd.read_csv(data)
X, y = df.drop(columns="diabetes"), df["diabetes"]
model = RandomForestClassifier(n_estimators=200, random_state=42)
model.fit(X, y)
joblib.dump(model, ROOT / "models" / "random_forest.joblib", compress=3)
print("Saved models/random_forest.joblib")
