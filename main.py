
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models
import schemas
import httpx

from database import engine, SessionLocal, Base


# Create database tables
Base.metadata.create_all(bind=engine)


# FastAPI application
app = FastAPI(
    title="Local AI Powered CRUD API",
    description="Student CRUD API with Local AI Integration",
    version="1.0.0"
)


# Database connection
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to Local AI CRUD API"
    }


# Health check
@app.get("/health")
def health():
    return {
        "status": "API is running"
    }


# CREATE STUDENT
@app.post("/students/", response_model=schemas.StudentResponse)
def create_student(
    student: schemas.StudentCreate,
    db: Session = Depends(get_db)
):
    existing_student = db.query(models.Student).filter(
        models.Student.email == student.email
    ).first()

    if existing_student:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    new_student = models.Student(
        name=student.name,
        age=student.age,
        department=student.department,
        email=student.email
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


# READ ALL STUDENTS
@app.get("/students/", response_model=list[schemas.StudentResponse])
def get_students(db: Session = Depends(get_db)):
    students = db.query(models.Student).all()
    return students


# UPDATE STUDENT
@app.put("/students/{student_id}", response_model=schemas.StudentResponse)
def update_student(
    student_id: int,
    student: schemas.StudentUpdate,
    db: Session = Depends(get_db)
):
    existing_student = db.query(models.Student).filter(
        models.Student.id == student_id
    ).first()

    if not existing_student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    duplicate_email = db.query(models.Student).filter(
        models.Student.email == student.email,
        models.Student.id != student_id
    ).first()

    if duplicate_email:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    existing_student.name = student.name
    existing_student.age = student.age
    existing_student.department = student.department
    existing_student.email = student.email

    db.commit()
    db.refresh(existing_student)

    return existing_student


# DELETE STUDENT
@app.delete("/students/{student_id}")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    student = db.query(models.Student).filter(
        models.Student.id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    db.delete(student)
    db.commit()

    return {
        "message": "Student deleted successfully",
        "student_id": student_id
    }


# LOCAL AI QUESTION AND ANSWER
@app.post("/ai/ask", response_model=schemas.AIResponse)
async def ask_ai(
    question: schemas.AIQuestion,
    db: Session = Depends(get_db)
):
    async with httpx.AsyncClient(timeout=120.0) as client:
        response = await client.post(
            "http://127.0.0.1:11434/api/generate",
            json={
                "model": "llama3.2:1b",
                "prompt": question.question,
                "stream": False
            }
        )

    if response.status_code != 200:
        raise HTTPException(
            status_code=500,
            detail="AI service error"
        )

    result = response.json()
    answer = result["response"]

    history = models.AIHistory(
        question=question.question,
        answer=answer
    )

    db.add(history)
    db.commit()
    db.refresh(history)

    return {
        "question": question.question,
        "answer": answer
    }


# VIEW AI QUESTION HISTORY
@app.get("/ai/history")
def get_ai_history(db: Session = Depends(get_db)):
    history = db.query(models.AIHistory).order_by(
        models.AIHistory.id.desc()
    ).all()

    return history


