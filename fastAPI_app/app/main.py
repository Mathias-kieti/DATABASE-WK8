from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas, crud
from .Database import SessionLocal, engine, Base


# create tables (if you prefer migrations, use Alembic)
Base.metadata.create_all(bind=engine)


app = FastAPI(title='Student Records API')


# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Student endpoints
@app.post('/students/', response_model=schemas.StudentRead)
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    existing = db.query(models.Student).filter(models.Student.student_number == student.student_number).first()
    if existing:
        raise HTTPException(status_code=400, detail='student_number already exists')
    return crud.create_student(db, student)


@app.get('/students/{student_id}', response_model=schemas.StudentRead)
def read_student(student_id: int, db: Session = Depends(get_db)):
    db_student = crud.get_student(db, student_id)
    if not db_student:
        raise HTTPException(status_code=404, detail='Student not found')
    return db_student


@app.get('/students/', response_model=list[schemas.StudentRead])
def read_students(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.list_students(db, skip=skip, limit=limit)


@app.put('/students/{student_id}', response_model=schemas.StudentRead)
def update_student(student_id: int, payload: schemas.StudentBase, db: Session = Depends(get_db)):
    updated = crud.update_student(db, student_id, payload.dict())
    if not updated:
        raise HTTPException(status_code=404, detail="Student not found")
    return updated