from sqlalchemy.orm import Session
from . import models, schemas
from datetime import date


# Students
def create_student(db: Session, student: schemas.StudentCreate):
    db_student = models.Student(
    student_number=student.student_number,
    first_name=student.first_name,
    last_name=student.last_name,
    email=str(student.email) if student.email else None,
    dob=student.dob
    )
    if student.profile:
        db_student.profile = models.StudentProfile(
        phone=student.profile.phone,
        address=student.profile.address,
        city=student.profile.city,
        country=student.profile.country
        )
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


def get_student(db: Session, student_id: int):
    return db.query(models.Student).filter(models.Student.id == student_id).first()


def list_students(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Student).offset(skip).limit(limit).all()


def update_student(db: Session, student_id: int, payload: dict):
    db_student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if not db_student:
        return None
    for k, v in payload.items():
        if hasattr(db_student, k):
            setattr(db_student, k, v)
    db.commit()
    db.refresh(db_student)
    return db_student


def delete_student(db: Session, student_id: int):
    db_student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if not db_student:
        return False
    db.delete(db_student)
    db.commit()
    return True


# Courses


def create_course(db: Session, course: schemas.CourseCreate):
    db_course = models.Course(course_code=course.course_code, title=course.title, credits=course.credits)
    db.add(db_course)
    db.commit()
    db.refresh(db_course)
    return db_course


def get_course(db: Session, course_id: int):
    return True