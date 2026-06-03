import json

def load_students():
    with open("students.json", "r", encoding="utf-8") as f:
        return json.load(f)

def save_students(students):
    with open("students.json", "w", encoding="utf-8") as f:
        json.dump(students, f, ensure_ascii=False, indent=4)

def add_student(name, age):
    students = load_students()
    new_id = max([s["id"] for s in students], default=0) + 1
    students.append({"id": new_id, "name": name, "age": age})
    save_students(students)