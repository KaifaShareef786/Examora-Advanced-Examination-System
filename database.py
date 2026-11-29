import sqlite3
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).parent
DB_PATH = BASE_DIR / "data" / "examora.db"

DB_PATH.parent.mkdir(parents=True, exist_ok=True)


def connect():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():

    with connect() as conn:

        conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            department TEXT,
            semester TEXT,
            email TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        conn.execute("""
        CREATE TABLE IF NOT EXISTS results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            exam_name TEXT NOT NULL,
            subject TEXT NOT NULL,
            obtained REAL NOT NULL,
            total REAL NOT NULL,
            exam_date TEXT,
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(student_id, exam_name, subject)
        )
        """)


# STUDENT MANAGEMENT

def add_student(student_id, name, department, semester, email):

    with connect() as conn:

        conn.execute("""
        INSERT INTO students
        (student_id, name, department, semester, email)
        VALUES (?, ?, ?, ?, ?)
        """, (
            student_id.strip(),
            name.strip(),
            department,
            semester,
            email
        ))


def update_student(student_id, name, department, semester, email):

    with connect() as conn:

        conn.execute("""
        UPDATE students
        SET name=?, department=?, semester=?, email=?
        WHERE student_id=?
        """, (
            name.strip(),
            department,
            semester,
            email,
            student_id
        ))


def delete_student(student_id):

    with connect() as conn:

        conn.execute(
            "DELETE FROM results WHERE student_id=?",
            (student_id,)
        )

        conn.execute(
            "DELETE FROM students WHERE student_id=?",
            (student_id,)
        )


# EXAM RESULT MANAGEMENT

def add_result(student_id, exam_name, subject,
              obtained, total, exam_date, notes):

    with connect() as conn:

        conn.execute("""
        INSERT INTO results
        (student_id, exam_name, subject,
         obtained, total, exam_date, notes)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            student_id,
            exam_name,
            subject,
            obtained,
            total,
            exam_date,
            notes
        ))


def delete_result(result_id):

    with connect() as conn:

        conn.execute(
            "DELETE FROM results WHERE id=?",
            (result_id,)
        )


# DATA RETRIEVAL

def students_df():

    with connect() as conn:

        return pd.read_sql_query(
            "SELECT * FROM students ORDER BY name",
            conn
        )


def results_df():

    with connect() as conn:

        query = """
        SELECT
            r.*,
            s.name,
            s.department,
            s.semester
        FROM results r
        LEFT JOIN students s
        ON r.student_id = s.student_id
        ORDER BY r.exam_date DESC
        """

        return pd.read_sql_query(query, conn)


# SYSTEM STATISTICS

def total_students():

    with connect() as conn:

        result = conn.execute(
            "SELECT COUNT(*) FROM students"
        ).fetchone()

        return result[0]


def total_results():

    with connect() as conn:

        result = conn.execute(
            "SELECT COUNT(*) FROM results"
        ).fetchone()

        return result[0]
