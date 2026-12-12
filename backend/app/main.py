from fastapi import FastAPI
from app.schemas.health import HealthCheck

app = FastAPI(title="QueryPilot",
    description="An AI-powered data analyst that converts natural-language questions into validated SQL queries and explains the results.",
    version="0.1.0")

@app.get("/")
def home():
    return {
        "message": "The app is running!"
    }

@app.get("/health", response_model=HealthCheck)
def health():
    return HealthCheck(status="Healthy")