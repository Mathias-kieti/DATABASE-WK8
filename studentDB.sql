-- Create database 
CREATE DATABASE IF NOT EXISTS studentdb
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;
USE studentdb;

-- Students table 
CREATE TABLE IF NOT EXISTS students (
  id INT AUTO_INCREMENT PRIMARY KEY,
  student_number VARCHAR(20) NOT NULL UNIQUE,
  first_name VARCHAR(100) NOT NULL,
  last_name  VARCHAR(100) NOT NULL,
  email VARCHAR(150) UNIQUE,
  dob DATE,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- Student profile 
CREATE TABLE IF NOT EXISTS student_profiles (
  student_id INT PRIMARY KEY,
  phone   VARCHAR(30),
  address VARCHAR(255),
  city    VARCHAR(100),
  country VARCHAR(100),
  FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- Courses table
CREATE TABLE IF NOT EXISTS courses (
  id INT AUTO_INCREMENT PRIMARY KEY,
  course_code VARCHAR(20) NOT NULL UNIQUE,
  title VARCHAR(150) NOT NULL,
  credits INT NOT NULL DEFAULT 3,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

--  Enrollments table 
CREATE TABLE IF NOT EXISTS enrollments (
  student_id  INT NOT NULL,
  course_id   INT NOT NULL,
  enrolled_on DATE NOT NULL DEFAULT CURRENT_DATE,
  grade       VARCHAR(5),
  PRIMARY KEY (student_id, course_id),
  FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
  FOREIGN KEY (course_id)  REFERENCES courses(id) ON DELETE CASCADE
) ENGINE=InnoDB;

--  indexes
CREATE INDEX idx_students_email ON students(email);
CREATE INDEX idx_courses_code ON courses(course_code);

-- Sample data
INSERT INTO students (student_number, first_name, last_name, email, dob) VALUES
  ('C026/0936', 'Mathias', 'Kieti', 'mathiaskieti@gmail.com', '2003-10-13'),
  ('C026/0978', 'Ronald', 'Mutua', 'ronaldmutua1@gmail.com', '2003-12-01');

INSERT INTO student_profiles (student_id, phone, address, city, country) VALUES
  (1, '+254719688799', '12 Riverside', 'Nairobi', 'Kenya'),
  (2, '+254712677657', 'Tom Mboya', 'Nairobi', 'Kenya');

INSERT INTO courses (course_code, title, credits) VALUES
  ('CCS3301', 'Machine Learning and AI', 3),
  ('CCS3202', 'Data Structures', 4);

INSERT INTO enrollments (student_id, course_id, enrolled_on) VALUES
  (1, 1, '2024-10-09'),
  (2, 1, '2023-02-12'),
  (2, 2, '2022-09-01');