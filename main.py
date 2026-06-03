from service_add import add_student
from service_query import query_student
from service_update import update_student
from service_delete import delete_student


def show_menu():
    print("\n========== 学生管理系统 ==========")
    print("1. 新增学生")
    print("2. 查询学生")
    print("3. 修改学生")
    print("4. 删除学生")
    print("5. 查看所有学生")
    print("0. 退出")
    print("==================================")


def main():
    while True:
        show_menu()
        choice = input("请选择功能: ").strip()

        if choice == "0":
            print("程序已退出")
            break

        elif choice == "1":
            name = input("请输入姓名: ").strip()
            age = int(input("请输入年龄: "))
            add_student(name, age)
            print("✓ 新增成功")

        elif choice == "2":
            sid = int(input("请输入学生ID: "))
            student = query_student(sid)
            if student:
                print(f"  ID: {student['id']}, 姓名: {student['name']}, 年龄: {student['age']}")
            else:
                print("✗ 未找到该学生")

        elif choice == "3":
            sid = int(input("请输入学生ID: "))
            name = input("新姓名(留空不修改): ").strip() or None
            age_input = input("新年龄(留空不修改): ").strip()
            age = int(age_input) if age_input else None
            if update_student(sid, name, age):
                print("✓ 修改成功")
            else:
                print("✗ 未找到该学生")

        elif choice == "4":
            sid = int(input("请输入学生ID: "))
            if delete_student(sid):
                print("✓ 删除成功")
            else:
                print("✗ 未找到该学生")

        elif choice == "5":
            # 直接读取 JSON 显示所有学生
            import json
            with open("students.json", "r", encoding="utf-8") as f:
                students = json.load(f)
            if not students:
                print("暂无学生数据")
            else:
                for s in students:
                    print(f"  ID: {s['id']}, 姓名: {s['name']}, 年龄: {s['age']}")

        else:
            print("无效选项，请重新选择")


if __name__ == "__main__":
    main()
