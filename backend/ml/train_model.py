"""Training template. Requires data/behaviour_dataset.csv with numeric features and label.
label=1 means genuine; label=0 means impostor/suspicious. No model is pre-trained.
"""
from pathlib import Path
import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "behaviour_dataset.csv"
OUTPUT = ROOT / "models" / "random_forest.joblib"

def main():
    if not DATA.exists():
        raise FileNotFoundError(f"Add a labelled dataset at {DATA}")
    df = pd.read_csv(DATA)
    if "label" not in df:
        raise ValueError("CSV needs a label column (1=genuine, 0=impostor).")
    X = df.drop(columns=["label"]).select_dtypes(include="number")
    y = df["label"]
    if X.empty or y.nunique() != 2:
        raise ValueError("Need numeric features and both classes.")
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=.2, random_state=42, stratify=y)
    model = RandomForestClassifier(n_estimators=200, random_state=42, class_weight="balanced")
    model.fit(Xtr, ytr)
    print(classification_report(yte, model.predict(Xte), zero_division=0))
    OUTPUT.parent.mkdir(exist_ok=True)
    joblib.dump(model, OUTPUT)
    print(f"Saved model: {OUTPUT}")

if __name__ == "__main__":
    main()
