
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from database import SessionLocal, init_db
from models import Feedback, Student, Course
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

app = FastAPI(title="University Feedback API")

# Enable CORS for local frontend testing
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

init_db()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class FeedbackCreate(BaseModel):
    StudentId: int
    CourseId: int
    Rating: int
    Comments: str = ""

class StudentOut(BaseModel):
    Id: int
    Name: str
    Email: str

    class Config:
        orm_mode = True

class CourseOut(BaseModel):
    Id: int
    Name: str
    Professor: str

    class Config:
        orm_mode = True

class FeedbackOut(BaseModel):
    Id: int
    Rating: int
    Comments: str
    CreatedAt: datetime
    student: Optional[StudentOut]
    course: Optional[CourseOut]

    class Config:
        orm_mode = True

@app.get("/feedbacks", response_model=list[FeedbackOut])
def get_feedbacks(db: Session = Depends(get_db)):
    return db.query(Feedback).all()

@app.post("/feedbacks")
def create_feedback(fb: FeedbackCreate, db: Session = Depends(get_db)):
    feedback = Feedback(**fb.dict())
    db.add(feedback)
    db.commit()
    db.refresh(feedback)
    return feedback

@app.get("/courses")
def get_courses(db: Session = Depends(get_db)):
    return db.query(Course).all()
