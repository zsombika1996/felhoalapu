from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base  # import Base from database.py

class Student(Base):
    __tablename__ = "Students"
    __table_args__ = {"schema": "dbo"}  # ensure dbo schema

    Id = Column(Integer, primary_key=True)
    Name = Column(String, nullable=False)
    Email = Column(String, nullable=False)

    feedbacks = relationship("Feedback", back_populates="student")


class Course(Base):
    __tablename__ = "Courses"
    __table_args__ = {"schema": "dbo"}

    Id = Column(Integer, primary_key=True)
    Name = Column(String, nullable=False)
    Professor = Column(String, nullable=False)

    feedbacks = relationship("Feedback", back_populates="course")


class Feedback(Base):
    __tablename__ = "Feedbacks"
    __table_args__ = {"schema": "dbo"}

    Id = Column(Integer, primary_key=True)
    StudentId = Column(Integer, ForeignKey("dbo.Students.Id"), nullable=False)
    CourseId = Column(Integer, ForeignKey("dbo.Courses.Id"), nullable=False)
    Rating = Column(Integer, nullable=False)
    Comments = Column(String, default="")
    CreatedAt = Column(DateTime, default=datetime.utcnow)

    student = relationship("Student", back_populates="feedbacks")
    course = relationship("Course", back_populates="feedbacks")
