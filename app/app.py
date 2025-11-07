"""
Simple PostgreSQL CRUD demo against `students` table.

Functions:
- getAllStudents(): list all students
- addStudent(first_name, last_name, email, enrollment_date): insert one
- updateStudentEmail(student_id, new_email): update email by id
- deleteStudent(student_id): delete by id

Run this file directly to demo all four operations in sequence.
"""

import os
import sys
import psycopg2
from psycopg2.extras import RealDictCursor

# Connection settings (your server runs on 5433)
DB_NAME = os.getenv("PGDATABASE", "school_db")
DB_USER = os.getenv("PGUSER", os.getenv("USER", "postgres"))
DB_PASS = os.getenv("PGPASSWORD", "")
DB_HOST = os.getenv("PGHOST", "localhost")
DB_PORT = int(os.getenv("PGPORT", "5433"))

def get_conn():
    """Create and return a new PostgreSQL connection."""
    try:
        return psycopg2.connect(
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASS,
            host=DB_HOST,
            port=DB_PORT,
        )
    except Exception as e:
        print("Failed to connect to database:", e, file=sys.stderr)
        raise

def getAllStudents():
    """Retrieve and print all students."""
    with get_conn() as conn, conn.cursor(cursor_factory=RealDictCursor) as cur:
        cur.execute("""
            SELECT student_id, first_name, last_name, email, enrollment_date
            FROM students
            ORDER BY student_id;
        """)
        rows = cur.fetchall()
        print("All students:")
        for r in rows:
            print(dict(r))
        return rows

def addStudent(first_name, last_name, email, enrollment_date):
    """Insert a new student and return the generated student_id."""
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute(
            """
            INSERT INTO students (first_name, last_name, email, enrollment_date)
            VALUES (%s, %s, %s, %s)
            RETURNING student_id;
            """,
            (first_name, last_name, email, enrollment_date),
        )
        new_id = cur.fetchone()[0]
        print(f"Inserted student_id={new_id}")
        return new_id

def updateStudentEmail(student_id, new_email):
    """Update a student's email by student_id. Return affected row count."""
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute(
            "UPDATE students SET email = %s WHERE student_id = %s;",
            (new_email, student_id),
        )
        print(f"Updated rows: {cur.rowcount}")
        return cur.rowcount

def deleteStudent(student_id):
    """Delete a student by student_id. Return affected row count."""
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("DELETE FROM students WHERE student_id = %s;", (student_id,))
        print(f"Deleted rows: {cur.rowcount}")
        return cur.rowcount

if __name__ == "__main__":
    print("\n-- Initial rows --")
    getAllStudents()

    print("\n-- Add student --")
    sid = addStudent("Ava", "Lee", "ava.lee@example.com", "2023-09-03")
    getAllStudents()

    print("\n-- Update email --")
    updateStudentEmail(sid, "ava.lee+updated@example.com")
    getAllStudents()

    print("\n-- Delete student --")
    deleteStudent(sid)
    getAllStudents()
