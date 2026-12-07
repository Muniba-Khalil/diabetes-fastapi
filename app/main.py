
from pathlib import Path

import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException

from app.schemas import PatientData

# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]
MODEL_PATH = BASE_DIR / "model" / "random_forest.pkl"
SCALER_PATH = BASE_DIR / "model" / "scaler.pkl"

# Load model and scaler
model = joblib.load(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)

FEATURES = [
    "age",
    "sex",
    "bmi",
    "systolic_bp",
    "diastolic_bp",
    "fasting_glucose",
    "hba1c",
    "fasting_insulin",
    "total_cholesterol",
    "hdl",
    "ldl",
    "triglycerides",
    "smoker",
    "physically_active",
    "family_history_diabetes",
]

app = FastAPI(
    title="Diabetes Prediction API",
    description="API for predicting diabetes using a Random Forest classifier.",
    version="1.0.0",
)


@app.get("/")
def home():
    return {"message": "Welcome to the Diabetes Prediction API"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/model")
def model_info():
    return {
        "model_name": type(model).__name__,
        "features": FEATURES,
        "number_of_features": len(FEATURES),
    }


@app.post("/predict")
def predict(patient: PatientData):
    try:
        patient_data = pd.DataFrame(
            [patient.model_dump()],
            columns=FEATURES
        )

        scaled_data = scaler.transform(patient_data)
        prediction = int(model.predict(scaled_data)[0])

        return {
            "model_name": type(model).__name__,
            "predicted_class": prediction,
            "prediction_label": (
                "Diabetes" if prediction == 1 else "No diabetes"
            ),
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(error)}"
        )