import json

def load_students():
    with open("students.json", "r", encoding="utf-8") as f:
        return json.load(f)

def save_students(students):
    with open("students.json", "w", encoding="utf-8") as f:
        json.dump(students, f, ensure_ascii=False, indent=4)

def update_student(student_id, name=None, age=None):
    students = load_students()
    for s in students:
        if s["id"] == student_id:
            if name: s["name"] = name
            if age: s["age"] = age
            save_students(students)
            return True
    return False