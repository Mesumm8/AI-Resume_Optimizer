# 💼 AI-Powered Resume Optimizer & ATS Scanner

A production-grade, multi-tier web service application designed to analyze candidate resumes against job descriptions, calculate semantic match data, and provide structure optimization advice. Built using a decoupled microservice architecture.

## 🏗️ Architecture Design

The system is split into two independent layers to mimic real-world enterprise software patterns:
1. **Frontend UI (Streamlit):** Handles client layout configurations, file tracking, and interactive graphs.
2. **RESTful Web Service Backend (FastAPI):** Acts as the secure application gateway, parses schemas using Pydantic, and handles communication with Google Gemini.

## 🛠️ Tech Stack & Microservices
- **Frontend Layer:** Streamlit, Requests Python client
- **REST API Layer:** FastAPI, Uvicorn, Pydantic (Data validation)
- **AI Analytics Module:** Google GenAI SDK (Gemini 2.5 Flash with strict JSON responses)