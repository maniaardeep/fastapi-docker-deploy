
from fastapi import FastAPI
from datetime import datetime

app = FastAPI(
    title="My FastAPI Application",
    description="FastAPI Docker CI/CD Demo",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "FastAPI Application Running!",
        "status": "success"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    }


@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {
        "user_id": user_id,
        "name": "Pradeep"
    }

@app.get("/version")
def version():
    return {
        "version": "2.0",
        "deployment": "GitHub Actions"
    }


@app.get("/version2")
def version2():
    return {
        "version": "2.0",
        "deployment": "GitHub Actions"
    }

@app.get("/version3")
def version3():
    return {
        "version": "2.0",
        "deployment": "GitHub Actions"
    }

@app.get("/version7")
def version7():
    return {
        "version": "2.0",
        "deployment": "GitHub Actions"
    }