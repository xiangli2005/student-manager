import json

def load_students():
    with open("students.json", "r", encoding="utf-8") as f:
        return json.load(f)

def query_student(student_id):
    students = load_students()
    for s in students:
        if s["id"] == student_id:
            return s
    return None