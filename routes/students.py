from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from models.student_model import Student, StudentResponse
from controllers.student_controller import StudentController
from database import get_db

router = APIRouter(prefix="/studens")

@router.get("/", response_model=list[StudentResponse])
def get_student(db: Session=Depends(get_db)):
    return StudentController.get_all(db)

@router.get("/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, db: Session=Depends(get_db)):
    return StudentController.get_by_id(student_id, db)

@router.post("/", response_model=StudentResponse)
def create_student(student: Student, db: Session=Depends(get_db)):
    return StudentController.create(student, db)

@router.put("/{student_id}", response_model=StudentResponse)
def update_student(student_id:int, student: Student):
    ...

@router.delete("/{student_id}")
def update_student(student_id:int,):
    ...