# Diabetes Prediction API using FastAPI

## Project Overview

This project deploys a Machine Learning model that predicts whether a patient is diabetic based on medical information from the Pima Indians Diabetes Dataset.

The model was trained using Scikit-learn and deployed as a REST API using FastAPI. Users can send patient information to the API and instantly receive a prediction.

---

## Problem Statement

Early prediction of diabetes helps healthcare professionals provide timely treatment and reduce the risk of severe complications. This project aims to build and deploy a machine learning model capable of predicting diabetes from patient health records.

---

## Dataset

Dataset: Pima Indians Diabetes Dataset

Target Variable:

Outcome

Features:

- Pregnancies
- Glucose
- BloodPressure
- SkinThickness
- Insulin
- BMI
- DiabetesPedigreeFunction
- Age

---

## Machine Learning Model

Algorithm Used:

- Random Forest Classifier

Model Saving Method:

- Joblib

Deployment Framework:

- FastAPI

---

## Project Structure

```
diabetes-model-deployment/
│
├── app.py
├── diabetes_model.joblib
├── requirements.txt
├── README.md
└── venv/
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/yourusername/diabetes-model-deployment.git
```

Navigate into the project

```bash
cd diabetes-model-deployment
```

Create a virtual environment

```bash
python -m venv venv
```

Activate it

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Running the API

Start the FastAPI server

```bash
uvicorn app:app --reload
```

The API will run at

```
http://127.0.0.1:8000
```

Interactive API Documentation

```
http://127.0.0.1:8000/docs
```

---

## Example Prediction Request

```json
{
  "Pregnancies": 2,
  "Glucose": 138,
  "BloodPressure": 62,
  "SkinThickness": 35,
  "Insulin": 0,
  "BMI": 33.6,
  "DiabetesPedigreeFunction": 0.127,
  "Age": 47
}
```

Example Response

```json
{
  "prediction": 1,
  "result": "Diabetic"
}
```

---

## Technologies Used

- Python
- FastAPI
- Scikit-learn
- Pandas
- NumPy
- Joblib
- Uvicorn

---

## Future Improvements

- Deploy the API to Render or Railway
- Add authentication
- Build a web interface with Streamlit
- Connect the API to a frontend application

---

## Author

Funbi Opemipo Olowojesiku

Data Analyst | Machine Learning Engineer | AI Engineer

GitHub:
https://github.com/Funbi-data

LinkedIn:
https://linkedin.com/in/funbiolowojesiku