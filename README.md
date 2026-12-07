# Assignment 2: Serve a Machine Learning Model Using FastAPI

## 1. Project Overview

This project implements and serves a machine learning model through a REST API using **FastAPI**.

The objective is to deploy the best-performing classifier selected in Assignment 1 and make diabetes predictions using patient health information submitted through an API request.

The project uses the **Random Forest Classifier** selected in Assignment 1. The trained model and its associated MinMaxScaler are loaded using Joblib to process incoming patient data and generate predictions.

## 2. Objectives

- Develop a REST API using FastAPI.
- Load the best-performing machine learning model from Assignment 1.
- Load the associated preprocessing scaler.
- Validate incoming patient data using Pydantic schemas.
- Implement endpoints for API information, health status, model information, and diabetes prediction.
- Handle invalid and missing input data.
- Test API functionality using curl commands.
- Document the project and provide testing evidence.

## 3. Technologies and Libraries

- **Python:** Programming language
- **FastAPI:** REST API framework
- **Uvicorn:** ASGI server
- **Scikit-learn:** Machine learning model and preprocessing
- **Pydantic:** Input data validation
- **Pandas:** Patient data handling
- **Joblib:** Saving and loading the model and scaler
- **OpenPyXL:** Excel dataset support

## 4. Machine Learning Model

The API uses the Random Forest Classifier selected as the best-performing model in Assignment 1.

The model is stored in `model/random_forest.pkl`.

The associated MinMaxScaler is stored in `model/scaler.pkl` and is used to preprocess incoming patient data before prediction.

The model receives 15 patient features:

1. Age
2. Sex
3. BMI
4. Systolic blood pressure
5. Diastolic blood pressure
6. Fasting glucose
7. HbA1c
8. Fasting insulin
9. Total cholesterol
10. HDL
11. LDL
12. Triglycerides
13. Smoker
14. Physically active
15. Family history of diabetes

## 5. Project Structure

```text
diabetes-fastapi/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── schemas.py
│   └── preprocessing.py
│
├── model/
│   ├── random_forest.pkl
│   └── scaler.pkl
│
├── data/
│   └── synthetic_diabetes.xlsx
│
├── tests/
│   └── curl_tests.txt
│
├── evidence/
│   └── Assignment2_Evidence.pdf
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 6. Installation and Setup

### Clone the repository

```bash
git clone https://github.com/Muniba-Khalil/diabetes-fastapi.git
cd diabetes-fastapi
```

### Create a virtual environment

```powershell
python -m venv .venv
```

### Activate the virtual environment

```powershell
.venv\Scripts\Activate.ps1
```

### Install dependencies

```bash
pip install -r requirements.txt
```

## 7. Running the API

Start the FastAPI application using Uvicorn:

```bash
uvicorn app.main:app --reload
```

The API runs at:

`http://127.0.0.1:8000`

Interactive API documentation is available at:

`http://127.0.0.1:8000/docs`

## 8. API Endpoints

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Returns the welcome message |
| GET | `/health` | Checks API health status |
| GET | `/model` | Returns model information and features |
| POST | `/predict` | Generates a diabetes prediction |

### Prediction Output

The prediction endpoint returns a JSON response containing:

- `model_name`: Name of the loaded classifier.
- `predicted_class`: Predicted class (0 or 1).
- `prediction_label`: Diabetes or No diabetes.

## 9. Input Validation and Error Handling

Pydantic schemas validate incoming patient information.

The API checks:

- Required patient fields.
- Numeric input values.
- Positive values for applicable measurements.
- Binary values for applicable categorical fields.

Invalid input and missing required fields are rejected with HTTP 422 validation responses.

Prediction errors are handled through HTTP exceptions.

## 10. API Testing

The API was tested using curl commands through the terminal.

The tests cover:

- Welcome endpoint.
- Health endpoint.
- Model information endpoint.
- Valid patient prediction.
- Invalid patient input.
- Missing required patient fields.

All curl test commands and their descriptions are provided in:

`tests/curl_tests.txt`

## 11. Example curl Commands

Start the API server before running these commands:

```powershell
uvicorn app.main:app --reload
```

### 1. Welcome Endpoint

```powershell
curl.exe http://127.0.0.1:8000/
```

### 2. Health Check

```powershell
curl.exe http://127.0.0.1:8000/health
```

### 3. Model Information

```powershell
curl.exe http://127.0.0.1:8000/model
```

### 4. Valid Diabetes Prediction

```powershell
curl.exe -X POST "http://127.0.0.1:8000/predict" -H "Content-Type: application/json" --% -d "{\"age\":45,\"sex\":1,\"bmi\":28.5,\"systolic_bp\":130,\"diastolic_bp\":85,\"fasting_glucose\":120,\"hba1c\":6.5,\"fasting_insulin\":15,\"total_cholesterol\":210,\"hdl\":45,\"ldl\":130,\"triglycerides\":150,\"smoker\":0,\"physically_active\":1,\"family_history_diabetes\":1}"
```

### 5. Invalid Input Test

This test uses a negative age to demonstrate input validation.

```powershell
curl.exe -X POST "http://127.0.0.1:8000/predict" -H "Content-Type: application/json" --% -d "{\"age\":-5,\"sex\":1,\"bmi\":28.5,\"systolic_bp\":130,\"diastolic_bp\":85,\"fasting_glucose\":120,\"hba1c\":6.5,\"fasting_insulin\":15,\"total_cholesterol\":210,\"hdl\":45,\"ldl\":130,\"triglycerides\":150,\"smoker\":0,\"physically_active\":1,\"family_history_diabetes\":1}"
```

### 6. Missing Fields Test

```powershell
curl.exe -X POST "http://127.0.0.1:8000/predict" -H "Content-Type: application/json" --% -d "{\"age\":45,\"sex\":1,\"bmi\":28.5}"
```

The invalid input and missing fields tests return HTTP 422 validation errors, while valid requests return the expected JSON responses.

## 12. Screenshots and Testing Evidence

A PDF document named `Muniba_Khalil_04162313016_Assignment_2_Report` is included in this repository.

It contains screenshots demonstrating:

- Successful API server startup.
- Successful GET endpoint responses.
- Successful diabetes prediction.
- Invalid input validation.
- Missing required fields validation.

The PDF provides visual evidence of the API implementation and testing process.

## 13. Repository

GitHub Repository:

https://github.com/Muniba-Khalil/diabetes-fastapi

## 14. Conclusion

This assignment demonstrates how to serve a previously trained machine learning classifier through a FastAPI REST API.

The implementation includes model loading, preprocessing, Pydantic input validation, prediction functionality, error handling, endpoint testing, and project documentation.
