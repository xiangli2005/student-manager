import json

def load_students():
    with open("students.json", "r", encoding="utf-8") as f:
        return json.load(f)

def save_students(students):
    with open("students.json", "w", encoding="utf-8") as f:
        json.dump(students, f, ensure_ascii=False, indent=4)

def delete_student(student_id):
    students = load_students()
    new_students = [s for s in students if s["id"] != student_id]
    if len(new_students) != len(students):
        save_students(new_students)
        return True
    return False