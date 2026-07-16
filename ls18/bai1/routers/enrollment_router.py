from fastapi import APIRouter, HTTPException, status
from sqlalchemy.orm import Session
from database import SessionLocal
from model.student import Student
from model.course import Course
from model.enrollment import Enrollment
from schenma.enrollment_schema import EnrollmentCreate
from datetime import datetime

router = APIRouter()

@router.post("/enrollments", status_code=status.HTTP_201_CREATED)
def create_enrollment(data: EnrollmentCreate):
    db: Session = SessionLocal()
    student = db.query(Student).filter(Student.id == data.student_id).first()
    if not student:
        db.close()
        raise HTTPException(status_code=404, detail="Student not found")
    course = db.query(Course).filter(Course.id == data.course_id).first()
    if not course:
        db.close()
        raise HTTPException(status_code=404, detail="Course not found")
    if student.status != "ACTIVE":
        db.close()
        raise HTTPException(status_code=400, detail="Student is not active")

    if course.status != "OPEN":
        db.close()
        raise HTTPException(status_code=400, detail="Course is closed")

    enrollment = db.query(Enrollment).filter(Enrollment.student_id == data.student_id,Enrollment.course_id == data.course_id).first()
    if enrollment:
        db.close()
        raise HTTPException(status_code=400, detail="Student already enrolled")

    total = db.query(Enrollment).filter(Enrollment.course_id == data.course_id).count()

    if total >= course.max_students:
        db.close()
        raise HTTPException(status_code=400, detail="Course is full")

    new_enrollment = Enrollment(
        student_id=data.student_id,
        course_id=data.course_id,
        enrolled_at=datetime
    )

    db.add(new_enrollment)
    db.commit()
    db.refresh(new_enrollment)
    db.close()

    return new_enrollment


@router.get("/students/{student_id}/courses")
def get_student_courses(student_id: int):
    db: Session = SessionLocal()

    student = db.query(Student).filter(Student.id == student_id).first()

    if not student:
        db.close()
        raise HTTPException(status_code=404, detail="Student not found")

    enrollments = db.query(Enrollment).filter(Enrollment.student_id == student_id).all()
    courses = []

    for enrollment in enrollments:
        course = db.query(Course).filter(Course.id == enrollment.course_id).first()

        if course:
            courses.append({
                "id": course.id,
                "name": course.name
            })

    db.close()

    return {
        "student_id": student.id,
        "full_name": student.full_name,
        "courses": courses
    }