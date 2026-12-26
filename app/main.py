
from fastapi import FastAPI

app = FastAPI(
    title="Student Management API",
    description="Learning FastAPI through practical development",
    version="1.0.0"
)


@app.get("/")
def home():
    return {"message": "Welcome to Student Management API"}


@app.get("/about")
def about():
    return {
        "project": "Student Management System",
        "framework": "FastAPI",
        "purpose": "Learning backend development"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/students")
def get_students():
    return {"students": ["rahul", "amit", "priya"]}


@app.get("/students/{student_id}")
def get_student(student_id: int):
    return {
        "student_id": student_id,
        "message": "Student details retrieved successfully"
    }

@app.get("/search-students")
def search_students(city: str, age: int):
    return {
        "city": city,
        "age": age,
        "message": "Students filtered successfully"
    }
@app.get("/search-students")
def search_students(city: str, age: int = 18):
    return {
        "city": city,
        "age": age
    }