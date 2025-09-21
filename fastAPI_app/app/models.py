from sqlalchemy import Column, Integer, String, Date, TIMESTAMP, ForeignKey, Table
from sqlalchemy.orm import relationship
from .Database import Base


class Student(Base):
    __tablename__ = 'students'
    id = Column(Integer, primary_key=True, index=True)
    student_number = Column(String(20), unique=True, nullable=False)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True)
    dob = Column(Date)


    profile = relationship('StudentProfile', uselist=False, back_populates='student', cascade='all, delete')
    enrollments = relationship('Enrollment', back_populates='student', cascade='all, delete')


class StudentProfile(Base):
    __tablename__ = 'student_profiles'
    student_id = Column(Integer, ForeignKey('students.id', ondelete='CASCADE'), primary_key=True)
    phone = Column(String(30))
    address = Column(String(255))
    city = Column(String(100))
    country = Column(String(100))


    student = relationship('Student', back_populates='profile')


class Course(Base):
    __tablename__ = 'courses'
    id = Column(Integer, primary_key=True, index=True)
    course_code = Column(String(20), unique=True, nullable=False)
    title = Column(String(150), nullable=False)
    credits = Column(Integer, nullable=False, default=3)


    enrollments = relationship('Enrollment', back_populates='course', cascade='all, delete')


class Enrollment(Base):
    __tablename__ = 'enrollments'
    student_id = Column(Integer, ForeignKey('students.id', ondelete='CASCADE'), primary_key=True)
    course_id = Column(Integer, ForeignKey('courses.id', ondelete='CASCADE'), primary_key=True)
    enrolled_on = Column(Date)
    grade = Column(String(5))


    student = relationship('Student', back_populates='enrollments')
    course = relationship('Course', back_populates='enrollments')