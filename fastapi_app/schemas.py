from pydantic import BaseModel, Field, ConfigDict

class PatientInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    age: int = Field(ge=1, le=120)
    sex: int = Field(ge=0, le=1)
    bmi: float = Field(gt=0, le=100)
    systolic_bp: float = Field(gt=0, le=300)
    diastolic_bp: float = Field(gt=0, le=200)
    fasting_glucose: float = Field(gt=0, le=1000)
    hba1c: float = Field(ge=0, le=30)
    fasting_insulin: float = Field(ge=0, le=10000)
    total_cholesterol: float = Field(gt=0, le=1500)
    hdl: float = Field(ge=0, le=500)
    ldl: float = Field(ge=0, le=1000)
    triglycerides: float = Field(ge=0, le=5000)
    smoker: int = Field(ge=0, le=1)
    physically_active: int = Field(ge=0, le=1)
    family_history_diabetes: int = Field(ge=0, le=1)

class PredictionResponse(BaseModel):
    model_name: str
    prediction: int
    prediction_label: str
