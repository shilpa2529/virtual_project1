from fastapi import FastAPI, Depends,HTTPException
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from pydantic import BaseModel
from typing import List
from sshcalculations import checknumbers, subjectMarks, totalMarks, averageMarks, gradeAssignment


DATABASE_URL = "sqlite:///./students.db"

engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    marks = Column(String)
    totalmarks = Column(Float)
    averagemarks = Column(Float)
    grade = Column(String)

Base.metadata.create_all(bind=engine)


app = FastAPI()

class StudentInput(BaseModel):
    id: int
    name: str
    marks: List[float]


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "Student API running with SQLite"}

@app.post("/add_students/")
def add_student(student: StudentInput, db: Session = Depends(get_db)):

    studentmarks=subjectMarks(student.marks)
    total = totalMarks(student.marks)
    average = averageMarks(student.marks)
    grade = gradeAssignment(average)

    marks_str = ",".join(map(str, student.marks))

    new_student = Student(
        id=student.id,
        name=student.name,
        marks=marks_str,
        totalmarks=total,
        averagemarks=average,
        grade=grade
    )

    db.add(new_student)
    db.commit()

    return {"message": "Student added successfully"}


@app.get("/students")
def get_students(db: Session = Depends(get_db)):
    students = db.query(Student).all()
    return students

@app.get("/students/id/{id}")
def get_student(id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == id).first()

    if not student:
        return {"message": "Student not found"}

    return student


@app.delete("/students/id/{id}")
def delete_student(id: int, db: Session = Depends(get_db)):

    student = db.query(Student).filter(Student.id == id).first()

    if not student:
        return {"message": "Student not found"}

    db.delete(student)
    db.commit()

    return {"message": "Student deleted"}