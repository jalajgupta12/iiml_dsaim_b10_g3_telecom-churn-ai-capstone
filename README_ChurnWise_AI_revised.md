# ChurnWise AI

> **AI-Powered Customer Churn Prediction & Retention Intelligence**

**Capstone Project**\
**IIM Lucknow --- Data Science & AI for Managers**\
**Batch 10 \| Group 3**

ChurnWise AI is an academic capstone application that explores how
Machine Learning and Generative AI can support telecom customer churn
analysis and retention planning. It combines trained classification
models for churn prediction with Google Gemini-powered customer analysis
and retention recommendations in an interactive web dashboard.

## 🚀 Project Overview

Customer churn is a significant challenge for telecom businesses. Losing
customers can affect recurring revenue, customer lifetime value, and
long-term business growth.

ChurnWise AI demonstrates an end-to-end AI application workflow that
helps users:

-   Estimate customer churn risk using trained Machine Learning models.
-   Compare different classification approaches.
-   Review customer-level churn predictions and probability estimates.
-   Generate contextual customer analysis using a Large Language Model
    (LLM).
-   Explore potential retention actions based on customer profile
    attributes.

The application is an academic prototype and decision-support
demonstration, not an automated customer decision system.

## 🎯 Project Objectives

-   Build and evaluate supervised Machine Learning models for telecom
    customer churn prediction.
-   Compare Logistic Regression, Decision Tree, and Random Forest
    models.
-   Integrate a deployed ML inference API with an interactive frontend.
-   Explore the use of Generative AI for customer-profile analysis and
    retention recommendations.
-   Deploy an end-to-end application using cloud-hosted frontend and
    backend services.

## 🌐 Live Application & API

-   **Application:** https://telecom-churn-ai-capstone.vercel.app/
-   **Backend API:** https://telecom-churn-ai-capstone.onrender.com/
-   **Interactive API documentation:**
    https://telecom-churn-ai-capstone.onrender.com/docs

The application is branded as **ChurnWise AI**. The deployed service
URLs currently retain the original `telecom-churn-ai-capstone` project
name.

## 🧠 AI Capabilities

### 1. Machine Learning --- Predictive Churn Analysis

The application provides three trained classification pipelines:

-   Logistic Regression
-   Decision Tree
-   Random Forest

The models use customer profile and service attributes such as:

-   Tenure
-   Monthly charges and total charges
-   Contract type
-   Internet service
-   Payment method
-   Online security and technical support
-   Other customer and subscription attributes

The selected model returns a churn classification and an estimated churn
probability.

### 2. Generative AI --- Customer Analysis

The application integrates Google's Gemini through the backend API.
Given a customer profile, Gemini generates natural-language analysis
that can include:

-   Churn risk assessment
-   Potential churn risk factors
-   Customer retention recommendations
-   Business insights

Gemini's output is generated analysis based on the supplied profile. It
is distinct from the trained ML model's prediction and probability.

## 🏗️ System Architecture

``` text
                         USER
                           |
                           v
                 Frontend Web Application
                        (Vercel)
                           |
                           v
                  FastAPI Backend (Render)
                     /             \
                    /               \
                   v                 v
            ML Prediction        LLM Analysis
                 API                 API
                   |                 |
                   v                 v
          Trained ML Pipelines    Google Gemini
          - Logistic Regression   Generative AI
          - Decision Tree              |
          - Random Forest              v
                   |            Customer Analysis
                   v            & Recommendations
             Churn Prediction          |
             & Probability             |
                   \                 /
                    \               /
                     v             v
                    Interactive Dashboard
```

## 🛠️ Technology Stack

  Component             Technology
  --------------------- ------------------
  Frontend              HTML, JavaScript
  UI styling            Tailwind CSS
  Data visualization    Chart.js
  Backend               Python, FastAPI
  Machine Learning      scikit-learn
  Model serialization   Joblib
  Generative AI         Google Gemini
  Gemini SDK            Google GenAI SDK
  Frontend deployment   Vercel
  Backend deployment    Render
  Version control       GitHub

## 📊 Machine Learning Workflow & Results

The project uses a telecom customer churn dataset based on the IBM Telco
Customer Churn dataset.

The ML workflow includes:

1.  Data exploration and understanding
2.  Data preprocessing and feature preparation
3.  Model training
4.  Model evaluation
5.  Model serialization
6.  Backend integration
7.  Deployment and API testing

### Model Evaluation

  Model                   Accuracy   Precision   Recall   F1 Score   ROC-AUC
  --------------------- ---------- ----------- -------- ---------- ---------
  Logistic Regression        73.8%       50.4%    78.3%      61.4%     0.841
  Decision Tree              75.5%       52.7%    75.9%      62.2%     0.832
  Random Forest              78.3%       61.8%    47.6%      53.8%     0.822

`<sub>`{=html}These are the exploratory evaluation results recorded from
the notebook experiments. They may differ from metrics shown elsewhere
in the dashboard if those displays use a different evaluation source or
dataset split.`</sub>`{=html}

Model selection depends on the business objective. In a churn-retention
context, recall is important because false negatives represent customers
who churn but were not identified as at risk. Precision, F1-score,
ROC-AUC, and the costs of different prediction errors should also be
considered.

### Model Artifacts

The backend loads the trained pipelines from the repository's `models/`
directory:

-   `models/logistic_regression.joblib`
-   `models/decision_tree.joblib`
-   `models/random_forest.joblib`

## 🤖 Generative AI Integration

Google Gemini is integrated through the FastAPI backend.

### Workflow

1.  The user supplies or selects a customer profile in the frontend.
2.  The frontend sends the profile to the backend.
3.  The backend prepares the request for Gemini.
4.  Gemini generates customer-level analysis.
5.  The backend returns the generated response.
6.  The frontend displays the analysis and recommendations.

The Gemini API key is configured as a backend environment variable. It
must not be committed to the repository or exposed in frontend
JavaScript.

## ⚙️ Backend API

The backend is built using FastAPI.

  ---------------------------------------------------------------------------
  Endpoint                    Method                  Purpose
  --------------------------- ----------------------- -----------------------
  `/`                         GET                     Backend root endpoint

  `/health`                   GET                     Health check and
                                                      loaded-model status

  `/predict?model_name=...`   POST                    Generate a churn
                                                      prediction using the
                                                      selected ML model

  `/llm-analyze`              POST                    Generate Gemini-based
                                                      customer analysis
  ---------------------------------------------------------------------------

Supported `model_name` values for `/predict`:

-   `logistic_regression`
-   `decision_tree`
-   `random_forest`

Refer to Swagger UI for the current request schemas, required fields,
and response examples:

https://telecom-churn-ai-capstone.onrender.com/docs

## 🖥️ Application Features

-   Interactive customer churn dashboard
-   Customer profile selection and analysis
-   ML-based churn prediction
-   Selection among three trained ML models
-   Churn probability visualization
-   Model performance comparison
-   Gemini-powered customer analysis
-   Potential churn risk factors
-   Customer retention recommendations
-   Business-oriented dashboard views

## 🚀 Deployment Architecture

### Frontend

The web application is deployed on Vercel:

https://telecom-churn-ai-capstone.vercel.app/

### Backend

The FastAPI application is deployed on Render:

https://telecom-churn-ai-capstone.onrender.com/

### Generative AI

Google Gemini is called from the backend using a securely configured
environment variable.

## 🔧 Configuration & Local Development

### Environment Variable

Configure the Gemini API key in the backend environment:

``` text
GEMINI_API_KEY=<your-gemini-api-key>
```

Never commit API keys, passwords, access tokens, or other secrets to
GitHub. Keep secrets on the backend and do not expose them in frontend
code.

### Run the Backend Locally

1.  Clone the repository.
2.  Create and activate a Python virtual environment.
3.  Install the dependencies listed in the repository's dependency file.
4.  Set `GEMINI_API_KEY` if you want to run Gemini analysis.
5.  Start the FastAPI application. If the application entry point is
    `app.py`, a typical command is:

``` bash
uvicorn app:app --reload
```

6.  Open the local Swagger documentation at
    `http://127.0.0.1:8000/docs`.

### Run the Frontend Locally

Serve `index.html` using a local web server or deploy it through the
configured Vercel project. Ensure the frontend API base URL points to
the backend environment being tested.

## 📚 Learning Outcomes

This project provided practical exploration of:

-   Supervised Machine Learning and classification
-   Data preprocessing and feature preparation
-   Model training and evaluation
-   Accuracy, precision, recall, F1-score, and ROC-AUC
-   Model serialization and inference
-   REST API development with FastAPI
-   Frontend and backend integration
-   Generative AI and prompt-based analysis
-   Secure API integration
-   Cloud deployment
-   Translating analytical outputs into business-oriented insights

## ⚠️ Project Limitations

-   The application is an academic prototype, not a production telecom
    customer-management platform.
-   Model performance reflects the available dataset and experimental
    evaluation setup; it may not generalize to other customer
    populations or future periods.
-   Predicted probabilities are model estimates, not guarantees of
    customer behaviour.
-   Gemini-generated explanations and recommendations may be incomplete
    or inaccurate and should be reviewed before any business action.
-   Dashboard KPIs or visualizations that are illustrative should not be
    interpreted as live operational business data.
-   The ML prediction and Gemini analysis are separate capabilities in
    the current application; the application does not claim a fully
    integrated Hybrid AI decision pipeline.

## 🔮 Future Enhancements

-   Improve model performance and probability calibration.
-   Add explainability techniques such as SHAP.
-   Evaluate models on additional and time-separated datasets.
-   Add prediction monitoring and model-drift checks.
-   Incorporate additional customer behavioural attributes.
-   Add authentication and role-based access for a production-oriented
    deployment.
-   Introduce API rate limiting, logging, and usage monitoring.
-   Explore a validated workflow that passes ML predictions to an LLM
    for grounded explanations and recommendations.

## 👨‍🎓 Project Context

**ChurnWise AI** is developed as a Capstone Project for the **Data
Science & AI for Managers** programme at **Indian Institute of
Management Lucknow (IIM Lucknow)**.

**Batch 10 \| Group 3**

------------------------------------------------------------------------

**ChurnWise AI --- Predict. Understand. Retain.**

*AI-Powered Customer Churn Prediction & Retention Intelligence*
