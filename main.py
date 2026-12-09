
from fastapi import FastAPI

app = FastAPI(
    title="My First CI/CD Application",
    description="A simple FastAPI application deployed using GitHub and Render",
    version="1.0"
)

@app.get("/")
def home():
    return {
        "message": "Hello! My FastAPI application is running.",
        "status": "success"
    }

@app.get("/students")
def get_students():
    return {
        "students": [
            {"id": 1, "name": "Ali"},
            {"id": 2, "name": "Ahmed"},
            {"id": 3, "name": "Sara"}
        ]
    }
