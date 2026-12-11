"""Model inference placeholder; returns None until a trained model is supplied."""
from pathlib import Path
import joblib

MODEL = Path(__file__).resolve().parents[2] / "models" / "random_forest.joblib"

def predict_genuine_probability(features):
    if not MODEL.exists():
        return None
    model = joblib.load(MODEL)
    names = getattr(model, "feature_names_in_", None)
    if names is None:
        raise RuntimeError("Model must retain training feature names.")
    row = [[features.get(name, 0.0) for name in names]]
    probs = model.predict_proba(row)[0]
    classes = list(model.classes_)
    if 1 not in classes:
        raise RuntimeError("Label 1 must represent genuine behaviour.")
    return float(probs[classes.index(1)])
