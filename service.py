import json
from pathlib import Path

DATA_FILE = Path("students.json")


def load_students():
    if not DATA_FILE.exists():
        return []

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_students(students):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(
            students,
            f,
            ensure_ascii=False,
            indent=4
        )


def create_student(name, age):
    students = load_students()

    new_student = {
        "id": len(students) + 1,
        "name": name,
        "age": age
    }

    students.append(new_student)

    save_students(students)


def get_students():
    return load_students()


def update_student(student_id, new_name, new_age):
    students = load_students()

    for student in students:
        if student["id"] == student_id:
            student["name"] = new_name
            student["age"] = new_age
            break

    save_students(students)


def delete_student(student_id):
    students = load_students()

    students = [
        s for s in students
        if s["id"] != student_id
    ]

    save_students(students)