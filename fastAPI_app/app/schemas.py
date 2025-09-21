from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import date


class StudentProfileCreate(BaseModel):
    phone: Optional[str]
    address: Optional[str]
    city: Optional[str]
    country: Optional[str]


class StudentBase(BaseModel):
    student_number: str
    first_name: str
    last_name: str
    email: Optional[EmailStr]
    dob: Optional[date]


class StudentCreate(StudentBase):
    profile: Optional[StudentProfileCreate]


class StudentRead(StudentBase):
    id: int
    profile: Optional[StudentProfileCreate]

class Config:
    orm_mode = True


class CourseBase(BaseModel):
    course_code: str
    title: str
    credits: int


class CourseCreate(CourseBase):
    pass


class CourseRead(CourseBase):
    id: int

class Config:
    orm_mode = True