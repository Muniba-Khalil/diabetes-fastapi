
from pathlib import Path

import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler

# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data" / "synthetic_diabetes.xlsx"
SCALER_PATH = BASE_DIR / "model" / "scaler.pkl"

# Load dataset
df = pd.read_excel(DATA_PATH)

X = df.drop("diabetes", axis=1)
y = df["diabetes"]

# Recreate the Assignment 1 training split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Fit scaler on training data
scaler = MinMaxScaler()
scaler.fit(X_train)

# Save scaler
joblib.dump(scaler, SCALER_PATH)

print("Scaler saved successfully:", SCALER_PATH)