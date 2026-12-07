from pydantic import BaseModel, Field


class PatientData(BaseModel):
    age: float = Field(gt=0)
    sex: int = Field(ge=0, le=1)
    bmi: float = Field(gt=0)
    systolic_bp: float = Field(gt=0)
    diastolic_bp: float = Field(gt=0)
    fasting_glucose: float = Field(gt=0)
    hba1c: float = Field(gt=0)
    fasting_insulin: float = Field(ge=0)
    total_cholesterol: float = Field(gt=0)
    hdl: float = Field(gt=0)
    ldl: float = Field(ge=0)
    triglycerides: float = Field(gt=0)
    smoker: int = Field(ge=0, le=1)
    physically_active: int = Field(ge=0, le=1)
    family_history_diabetes: int = Field(ge=0, le=1)