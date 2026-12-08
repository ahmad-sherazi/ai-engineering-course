import logging
from fastapi import APIRouter, HTTPException
from app.schemas.student import Student, StudentIn

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/students", tags=["students"])

students: dict[int, Student] = {}

@router.post("", response_model=Student, status_code=201)
async def create_student(student: StudentIn) -> Student:
    new_id = len(students) + 1
    new_student = Student(id=new_id, **student.model_dump())
    students[new_id] = new_student
    logger.info("Student ban gaya: id=%s", new_id)
    return new_student

@router.get("", response_model=list[Student])
async def list_students() -> list[Student]:
    return list(students.values())

@router.get("/{student_id}", response_model=Student)
async def get_student(student_id: int) -> Student:
    student = students.get(student_id)
    if student is None:
        logger.warning("Student nahi mila: id=%s", student_id)
        raise HTTPException(status_code=404, detail="Student nahi mila")
    return student

@router.delete("/{student_id}", status_code=204)
async def delete_student(student_id: int) -> None:
    if student_id not in students:
        logger.warning("Delete ke liye student nahi mila: id=%s", student_id)
        raise HTTPException(status_code=404, detail="Student nahi mila")
    del students[student_id]
    logger.info("Student hata diya: id=%s", student_id)