from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import joblib
import pandas as pd

# ===========================
# Load trained model
# ===========================
model = joblib.load("diabetes_model.joblib")

# ===========================
# Create FastAPI app
# ===========================
app = FastAPI(
    title="Diabetes Prediction App"
)

# ===========================
# Templates
# ===========================
templates = Jinja2Templates(directory="templates")


# ===========================
# Home Page
# ===========================
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"request": request}
    )


# ===========================
# Prediction Route
# ===========================
@app.post("/predict", response_class=HTMLResponse)
async def predict(
    request: Request,
    Pregnancies: int = Form(...),
    Glucose: float = Form(...),
    BloodPressure: float = Form(...),
    SkinThickness: float = Form(...),
    Insulin: float = Form(...),
    BMI: float = Form(...),
    DiabetesPedigreeFunction: float = Form(...),
    Age: int = Form(...)
):

    # Create dataframe
    input_data = pd.DataFrame([{
        "Pregnancies": Pregnancies,
        "Glucose": Glucose,
        "BloodPressure": BloodPressure,
        "SkinThickness": SkinThickness,
        "Insulin": Insulin,
        "BMI": BMI,
        "DiabetesPedigreeFunction": DiabetesPedigreeFunction,
        "Age": Age
    }])

    # Predict
    prediction = model.predict(input_data)[0]

    # Convert prediction to text
    result = "Diabetic" if prediction == 1 else "Not Diabetic"

    # Return HTML page
    return templates.TemplateResponse(
    request=request,
    name="result.html",
    context={
        "request": request,
        "prediction": result
    }
)
    