from fastapi import APIRouter, HTTPException
from models import Student
from database import get_connection, dict_from_row

router = APIRouter()


@router.get("/students") # TODO: Replace ??? with correct endpoint path
def get_all_students():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM students')
    rows = cursor.fetchall()
    conn.close()
    
    # convert each row to a dictionary
    students = []
    for row in rows:
        students.append(dict_from_row(row))
    
    result = {}
    result["students"] = students
    result["count"] = len(students)
    return result


@router.get("/students/by-major") # TODO: Replace ??? with correct endpoint path
def get_students_by_major(major: str):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM students WHERE major = ?', (major,))
    rows = cursor.fetchall()
    conn.close()
    
    # convert rows to list of dictionaries
    students = []
    for row in rows:
        students.append(dict_from_row(row))
    
    result = {}
    result["students"] = students
    result["count"] = len(students)
    result["major"] = major
    return result


@router.get("/students/by-gpa") # TODO: Replace ??? with correct endpoint path
def get_students_by_gpa(min_gpa: float):
    # check if gpa is valid
    if min_gpa < 0.0 or min_gpa > 4.0:
        raise HTTPException(status_code=400, detail="GPA must be between 0.0 and 4.0")
    
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM students WHERE gpa >= ?', (min_gpa,))
    rows = cursor.fetchall()
    conn.close()
    
    # convert rows to list of dictionaries
    students = []
    for row in rows:
        students.append(dict_from_row(row))
    
    result = {}
    result["students"] = students
    result["count"] = len(students)
    result["min_gpa"] = min_gpa
    return result


@router.get("/students/{student_id}") # TODO: Replace ??? with correct endpoint path
def get_student(student_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM students WHERE id = ?', (student_id,))
    row = cursor.fetchone()
    conn.close()
    
    # check if student exists
    if row is None:
        raise HTTPException(status_code=404, detail=f"Student with ID {student_id} not found")
    
    # convert row to dictionary and return
    student = dict_from_row(row)
    return student


@router.post("/students", status_code=201) # TODO: Replace ??? with correct endpoint path
def create_student(student: Student):
    # check if name is empty
    if student.name == "":
        raise HTTPException(status_code=400, detail="Name cannot be empty")
    
    # check if major is empty
    if student.major == "":
        raise HTTPException(status_code=400, detail="Major cannot be empty")
    
    # check if gpa is valid
    if student.gpa < 0.0 or student.gpa > 4.0:
        raise HTTPException(status_code=400, detail="GPA must be between 0.0 and 4.0")
    
    # add student to database
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO students (name, email, major, gpa, enrollment_year) VALUES (?, ?, ?, ?, ?)',
        (student.name, student.email, student.major, student.gpa, student.enrollment_year)
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    
    # build result
    result = {}
    result["id"] = new_id
    result["name"] = student.name
    result["email"] = student.email
    result["major"] = student.major
    result["gpa"] = student.gpa
    result["enrollment_year"] = student.enrollment_year
    return result


@router.put("/students/{student_id}") # TODO: Replace ??? with correct endpoint path
def update_student(student_id: int, student: Student):
    # check if name is empty
    if student.name == "":
        raise HTTPException(status_code=400, detail="Name cannot be empty")
    
    # check if major is empty
    if student.major == "":
        raise HTTPException(status_code=400, detail="Major cannot be empty")
    
    # check if gpa is valid
    if student.gpa < 0.0 or student.gpa > 4.0:
        raise HTTPException(status_code=400, detail="GPA must be between 0.0 and 4.0")
    
    conn = get_connection()
    cursor = conn.cursor()
    
    # check if student exists
    cursor.execute('SELECT * FROM students WHERE id = ?', (student_id,))
    row = cursor.fetchone()
    if row is None:
        conn.close()
        raise HTTPException(status_code=404, detail=f"Student with ID {student_id} not found")
    
    # update the student in database
    cursor.execute(
        'UPDATE students SET name = ?, email = ?, major = ?, gpa = ?, enrollment_year = ? WHERE id = ?',
        (student.name, student.email, student.major, student.gpa, student.enrollment_year, student_id)
    )
    conn.commit()
    conn.close()
    
    # build result
    result = {}
    result["id"] = student_id
    result["name"] = student.name
    result["email"] = student.email
    result["major"] = student.major
    result["gpa"] = student.gpa
    result["enrollment_year"] = student.enrollment_year
    return result


@router.delete("/students/{student_id}") # TODO: Replace ??? with correct endpoint path
def delete_student(student_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    
    # check if student exists
    cursor.execute('SELECT * FROM students WHERE id = ?', (student_id,))
    row = cursor.fetchone()
    if row is None:
        conn.close()
        raise HTTPException(status_code=404, detail=f"Student with ID {student_id} not found")
    
    # delete the student from database
    cursor.execute('DELETE FROM students WHERE id = ?', (student_id,))
    conn.commit()
    conn.close()
    
    # return success message
    result = {}
    result["message"] = "Student deleted successfully"
    return result
