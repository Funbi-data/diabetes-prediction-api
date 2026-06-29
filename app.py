from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

# Load the trained model
model = joblib.load("diabetes_model.joblib")

# Create FastAPI app
app = FastAPI(
    title="Diabetes Prediction API",
    description="Predicts whether a patient is diabetic using a trained Random Forest model.",
    version="1.0"
)

# Input data model
class Patient(BaseModel):
    Pregnancies: int
    Glucose: float
    BloodPressure: float
    SkinThickness: float
    Insulin: float
    BMI: float
    DiabetesPedigreeFunction: float
    Age: int

# Home endpoint
@app.get("/")
def home():
    return {"message": "Welcome to the Diabetes Prediction API"}

# Prediction endpoint
@app.post("/predict")
def predict(data: Patient):

    input_data = pd.DataFrame([{
        "Pregnancies": data.Pregnancies,
        "Glucose": data.Glucose,
        "BloodPressure": data.BloodPressure,
        "SkinThickness": data.SkinThickness,
        "Insulin": data.Insulin,
        "BMI": data.BMI,
        "DiabetesPedigreeFunction": data.DiabetesPedigreeFunction,
        "Age": data.Age
    }])

    prediction = model.predict(input_data)[0]

    return {
        "prediction": int(prediction),
        "result": "Diabetic" if prediction == 1 else "Not Diabetic"
    }