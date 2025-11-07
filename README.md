# PostgreSQL CRUD Application — Students Database
Author: Hamda Khalif  
Student Number: 101237070

## Project Overview
This project demonstrates how to interact with a PostgreSQL database using a Python application.  
The database contains a single table named `students`, and the application performs full CRUD operations.

The following functions are implemented in `app.py`:

| Function Name | Description |
|---------------|-------------|
| getAllStudents() | Retrieves and displays all students from the database |
| addStudent(first_name, last_name, email, enrollment_date) | Inserts a new student record |
| updateStudentEmail(student_id, new_email) | Updates the email of an existing student |
| deleteStudent(student_id) | Deletes a student by student_id |

The application connects to PostgreSQL using the `psycopg2` library.

---

## Technologies Used
- PostgreSQL (running locally on port 5433)
- Python 3.10+
- psycopg2-binary (Python PostgreSQL adapter)
- Terminal or pgAdmin 4 for database visualization

---

## Repository Structure
postgres-crud-students/
├─ db/
│ ├─ schema.sql
│ └─ seed.sql
├─ app/
│ └─ app.py
├─ .env.example
└─ README.md


---

## Database Scripts

### db/schema.sql

CREATE TABLE IF NOT EXISTS students (
student_id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
first_name TEXT NOT NULL,
last_name TEXT NOT NULL,
email TEXT NOT NULL UNIQUE,
enrollment_date DATE
);


### db/seed.sql

INSERT INTO students (first_name, last_name, email, enrollment_date) VALUES
('John', 'Doe', 'john.doe@example.com
', '2023-09-01'),
('Jane', 'Smith', 'jane.smith@example.com
', '2023-09-01'),
('Jim', 'Beam', 'jim.beam@example.com
', '2023-09-02');


---

## Database Setup (if needed)

Run these commands in the terminal to set up the database from the scripts:

createdb -p 5433 school_db
psql -p 5433 -d school_db -f db/schema.sql
psql -p 5433 -d school_db -f db/seed.sql

---

## Running the Application

1. Navigate to the `app` directory:

cd app


2. Create and activate a virtual environment:

python3 -m venv .venv
source .venv/bin/activate


3. Install dependencies:

pip install psycopg2-binary


4. Run the application:


The application will:
- Display all students
- Insert a new student
- Update that student's email
- Delete the student
- Display the final list of students

---

## Expected Output Example

-- Initial rows --
{'student_id': 1, 'first_name': 'John', 'last_name': 'Doe', 'email': 'john.doe@example.com
', 'enrollment_date': datetime.date(2023, 9, 01)}
{'student_id': 2, 'first_name': 'Jane', 'last_name': 'Smith', 'email': 'jane.smith@example.com
', 'enrollment_date': datetime.date(2023, 9, 01)}
{'student_id': 3, 'first_name': 'Jim', 'last_name': 'Beam', 'email': 'jim.beam@example.com
', 'enrollment_date': datetime.date(2023, 9, 02)}

-- Add student --
Inserted student_id=4

-- Update student email --
Updated rows: 1

-- Delete student --
Deleted rows: 1

-- Final rows --
(Back to the original 3 students)


---

## Video Demonstration Requirements
Your video must show:
1. Opening pgAdmin or psql to view the students table
2. Running the Python application
3. Showing changes in the database after INSERT, UPDATE, DELETE

Upload your video to YouTube, Google Drive, or similar platform.

Video Link (insert here):

---

## End of Documentation




