CREATE DATABASE student_db;

USE student_db;

CREATE TABLE students (
    reg_no VARCHAR(20) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    course VARCHAR(50) NOT NULL,
    semester INT NOT NULL,
    phone VARCHAR(10) NOT NULL UNIQUE,
    marks INT NOT NULL
);