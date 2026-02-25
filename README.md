# Student Record Management System

REST API

# Setup

Install dependencies:
pip install -r requirements.txt

Run the server:
uvicorn main:app --reload

Then go to the link (http://localhost:8000/docs) to test the API.

# Endpoints

- GET /students - get all students
- GET /students/{student_id} - get one student
- POST /students - add a new student
- PUT /students/{student_id} - update a student
- DELETE /students/{student_id} - delete a student
- GET /students/by-major?major=Computer Science - filter by major
- GET /students/by-gpa?min_gpa=3.5 - filter by minimum GPA

# Status Codes

- 200 OK - success
- 201 Created - student created
- 400 Bad Request - invalid input (empty name, bad GPA, etc)
- 404 Not Found - student doesnt exist

# Examples

POST /students - create a student:
Request:
{
  "name": "Griselda Ramirez",
  "email": "gramirez@gmail.com",
  "major": "Computer Science",
  "gpa": 3.7,
  "enrollment_year": 2022
}
Response:
{
  "id": 1,
  "name": "Griselda Ramirez",
  "email": "gramirez@gmail.com",
  "major": "Computer Science",
  "gpa": 3.7,
  "enrollment_year": 2022
}

GET /students - get all students:
{
  "students": [...],
  "count": 1
}

GET /students/by-gpa?min_gpa=3.5 - filter by GPA:
{
  "students": [...],
  "count": 2,
  "min_gpa": 3.5
}

