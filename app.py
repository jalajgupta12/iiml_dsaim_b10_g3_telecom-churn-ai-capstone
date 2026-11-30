
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import joblib
import os
from pathlib import Path
from google import genai

app = FastAPI(title="Telecom Churn Prediction API")

# Allow the Vercel frontend to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load all trained ML pipelines
MODEL_DIR = Path("models")

models = {
    "logistic_regression": joblib.load(
        MODEL_DIR / "logistic_regression.joblib"
    ),
    "decision_tree": joblib.load(
        MODEL_DIR / "decision_tree.joblib"
    ),
    "random_forest": joblib.load(
        MODEL_DIR / "random_forest.joblib"
    ),
}

# Customer input features in the expected model order
FEATURES = [
    "gender",
    "SeniorCitizen",
    "Partner",
    "Dependents",
    "tenure",
    "PhoneService",
    "MultipleLines",
    "InternetService",
    "OnlineSecurity",
    "OnlineBackup",
    "DeviceProtection",
    "TechSupport",
    "StreamingTV",
    "StreamingMovies",
    "Contract",
    "PaperlessBilling",
    "PaymentMethod",
    "MonthlyCharges",
    "TotalCharges"
]


@app.get("/")
def home():
    return {
        "message": "Telecom Churn Prediction API is running",
        "models_loaded": list(models.keys())
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "models_loaded": list(models.keys())
    }


@app.post("/predict")
def predict(customer: dict, model_name: str = "logistic_regression"):

    # Validate model selection
    if model_name not in models:
        return {
            "error": "Invalid model selection",
            "available_models": list(models.keys())
        }

    selected_model = models[model_name]

    # Prepare customer input
    df = pd.DataFrame([customer])
    df = df[FEATURES]

    # Predict churn
    prediction = int(selected_model.predict(df)[0])

    # Calculate churn probability
    probability = None
    if hasattr(selected_model, "predict_proba"):
        probability = float(selected_model.predict_proba(df)[0][1])

    return {
        "model_used": model_name,
        "prediction": prediction,
        "churn": "Yes" if prediction == 1 else "No",
        "churn_probability": probability
    }


@app.post("/llm-analyze")
def llm_analyze(customer: dict):

    api_key = os.environ.get("GEMINI_API_KEY")

    if not api_key:
        return {"error": "Gemini API key is not configured"}

    client = genai.Client(api_key=api_key)

    prompt = f"""
    You are a telecom customer churn analyst.

    Analyze the following customer profile and assess the likelihood
    and potential reasons for customer churn.

    Customer profile:
    {customer}

    Provide your response in these sections:

    1. Churn Risk: High, Medium, or Low
    2. Key Churn Risk Factors
    3. Customer Retention Recommendations
    4. Business Insights

    Be concise, practical and business-oriented.
    Do not claim certainty. Base your analysis only on the
    customer information provided.
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return {
        "analysis": response.text
    }
