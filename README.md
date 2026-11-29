# Telecom Customer Churn Prediction Using AI

> An AI-powered Telecom Customer Churn Prediction and Retention Intelligence platform combining Machine Learning, Generative AI (LLM), and an exploratory Hybrid AI approach.

## 🚀 Project Overview

Customer churn is one of the key challenges faced by telecom companies. Losing customers impacts revenue, customer lifetime value, and business growth.

This project explores how Artificial Intelligence can help telecom businesses identify customers at risk of churn, understand potential churn drivers, and generate actionable retention recommendations.

The application combines a traditional Machine Learning model for churn prediction with Generative AI-powered customer analysis, providing an interactive dashboard for exploring customer churn risk and retention strategies.

## 🎯 Project Objectives

- Predict the likelihood of a telecom customer churning using Machine Learning.
- Explore the application of Large Language Models (LLMs) in customer churn analysis.
- Generate customer-specific churn insights and retention recommendations.
- Explore a Hybrid AI approach combining predictive ML and generative AI insights.
- Build and deploy an interactive AI-powered web application.

## 🌐 Live Application

**Live Demo:**  
https://telecom-churn-ai-capstone.vercel.app/

**Backend API:**  
https://telecom-churn-ai-capstone.onrender.com/

**API Documentation:**  
https://telecom-churn-ai-capstone.onrender.com/docs

## 🧠 AI Approaches Explored

### 1. Machine Learning – Predictive Churn Analysis

A supervised Machine Learning model trained using telecom customer data to predict whether a customer is likely to churn.

The model uses customer attributes such as:

- Tenure
- Monthly charges
- Contract type
- Internet service
- Payment method
- Customer services and subscriptions
- Other customer profile attributes

The trained ML pipeline processes customer inputs and generates a churn prediction along with a predicted probability.

### 2. LLM-Based Customer Analysis

Generative AI is used to analyze customer profiles and generate contextual insights.

The application integrates Google's Gemini through a backend API to generate:

- Churn risk assessment
- Key churn risk factors
- Customer retention recommendations
- Business insights

Unlike the traditional ML model, the LLM provides contextual reasoning and recommendations based on the customer profile submitted to the application.

### 3. Hybrid AI – ML + LLM

The project also explores a Hybrid AI approach combining predictive Machine Learning outputs and Generative AI capabilities.

The conceptual approach aims to combine:

- Predictive capability of Machine Learning
- Contextual analysis of Generative AI
- Customer-specific retention recommendations
- Business-oriented interpretation of predictions

The Hybrid AI component in the current application is an exploratory demonstration and is not yet a fully integrated, validated production pipeline.

## 🏗️ System Architecture

```text
                    USER
                     |
                     v
         Frontend Web Application
              (Vercel)
                     |
          -----------------------
          |                     |
          v                     v
   ML Prediction            LLM Analysis
     Endpoint                Endpoint
          |                     |
          v                     v
      FastAPI Backend (Render)
          |                     |
          v                     v
   Trained ML Model        Gemini API
   (churn_model.pkl)       (Generative AI)
          |                     |
          v                     v
   Churn Probability      AI Insights & Advice
          |                     |
          -----------------------
                     |
                     v
          Interactive Dashboard
```

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML, JavaScript |
| UI Styling | Tailwind CSS |
| Data Visualization | Chart.js |
| Backend | Python, FastAPI |
| Machine Learning | Scikit-learn |
| Model Serialization | Joblib |
| Generative AI | Google Gemini API |
| AI SDK | Google GenAI SDK |
| Frontend Deployment | Vercel |
| Backend Deployment | Render |
| Version Control | GitHub |

## 📊 Machine Learning

The project uses a telecom customer churn dataset based on the IBM Telco Customer Churn dataset.

The ML workflow includes:

1. Data exploration and understanding
2. Data preprocessing
3. Feature preparation
4. Model training
5. Model evaluation
6. Model serialization
7. Backend integration
8. Deployment

### Models Explored

- Logistic Regression
- Decision Tree
- Random Forest

### Exploratory Model Evaluation

| Model | Accuracy | Precision | Recall | F1 Score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 73.8% | 50.4% | 78.3% | 61.4% | 0.841 |
| Decision Tree | 75.5% | 52.7% | 75.9% | 62.2% | 0.832 |
| Random Forest | 78.3% | 61.8% | 47.6% | 53.8% | 0.822 |

<sub>These are exploratory model evaluation results from the notebook experiments. They are not necessarily the metrics currently displayed throughout the dashboard.</sub>

The trained ML pipeline is serialized and loaded by the backend for real-time predictions.

## 🤖 Generative AI Integration

The application integrates Google Gemini to provide contextual customer churn analysis.

### Workflow

1. User selects or enters a customer profile.
2. The frontend sends the customer information to the backend.
3. The FastAPI backend constructs the analysis prompt.
4. The backend invokes the Gemini API.
5. Gemini generates customer-specific analysis.
6. The backend returns the response.
7. The frontend displays the AI-generated insights.

### AI-Generated Insights

- Churn Risk
- Key Churn Risk Factors
- Customer Retention Recommendations
- Business Insights

### Integration Architecture

```text
Frontend (Vercel)
        |
        v
FastAPI Backend (Render)
        |
        v
Google Gemini API
        |
        v
AI-Generated Analysis
        |
        v
Frontend Dashboard
```

The Gemini API key is maintained as a backend environment variable and is not exposed in the frontend.

## ⚙️ Backend API

The backend is built using FastAPI.

### Endpoints

| Endpoint | Method | Purpose |
|---|---|---|
| `/` | GET | Backend root endpoint |
| `/health` | GET | Health check |
| `/predict` | POST | ML churn prediction |
| `/llm-analyze` | POST | Generative AI customer analysis |

API documentation is available through Swagger UI:

https://telecom-churn-ai-capstone.onrender.com/docs

## 🖥️ Application Features

- Interactive customer churn dashboard
- Customer profile selection
- ML-based churn prediction
- Churn probability visualization
- Customer risk analysis
- Gemini-powered customer insights
- Retention recommendations
- Business-oriented dashboard views
- Exploratory Hybrid AI visualization

## 🚀 Deployment Architecture

### Frontend

The web application is deployed on Vercel.

**URL:** https://telecom-churn-ai-capstone.vercel.app/

### Backend

The Python FastAPI application is deployed on Render.

**URL:** https://telecom-churn-ai-capstone.onrender.com/

### Generative AI

Google Gemini API is integrated through the backend using a securely configured environment variable.

### End-to-End Flow

```text
User
 |
 v
Vercel Frontend
 |
 v
Render FastAPI Backend
 |
 +--------------------+
 |                    |
 v                    v
ML Model          Gemini API
 |                    |
 v                    v
Prediction        AI Analysis
 |                    |
 +--------------------+
          |
          v
    Web Dashboard
```

## 📚 Learning Outcomes

Through this project, the following concepts were explored and implemented:

- Supervised Machine Learning
- Classification
- Model evaluation
- Precision, Recall, F1 Score and ROC-AUC
- Feature preprocessing
- Model deployment
- REST APIs
- FastAPI
- Frontend and backend integration
- Generative AI
- Prompt-based analysis
- API integration
- AI application architecture
- Cloud deployment
- AI-assisted application development

## ⚠️ Project Limitations

- The LLM pilot experimentation was conducted on a limited sample and is exploratory.
- The Hybrid AI implementation is currently demonstrative rather than a fully integrated production solution.
- Some dashboard KPIs, comparative visualizations, and business intelligence elements are illustrative.
- The application is an academic prototype and is not intended for production telecom customer management or automated customer decision-making.

## 🔮 Future Enhancements

- Implement a fully integrated Hybrid AI pipeline.
- Improve model performance and model calibration.
- Integrate explainability techniques such as SHAP.
- Add automated monitoring of prediction performance.
- Incorporate larger datasets and additional customer behavioral attributes.
- Implement authentication and role-based access.
- Introduce API rate limiting and usage monitoring.
- Integrate a customer retention campaign management workflow.

## 👨‍🎓 Project Context

This project was developed as part of the Executive Programme in Data Science & AI for Managers at Indian Institute of Management Lucknow (IIM Lucknow).

The project demonstrates the practical exploration of Machine Learning and Generative AI in solving a business problem using an end-to-end AI application architecture.

---

**Machine Learning + Generative AI + Business Intelligence**

*Exploring how AI can transform customer churn prediction into actionable customer retention intelligence.*
