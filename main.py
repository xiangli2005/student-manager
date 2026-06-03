from service import (
    create_student,
    get_students,
    update_student,
    delete_student
)


def show_menu():
    print("\n==========")
    print("1.新增学生")
    print("2.查询学生")
    print("3.修改学生")
    print("4.删除学生")
    print("5.退出")
    print("==========")


while True:

    show_menu()

    choice = input("请选择：")

    if choice == "1":

        name = input("姓名：")
        age = int(input("年龄："))

        create_student(name, age)

        print("新增成功")

    elif choice == "2":

        students = get_students()

        if not students:
            print("暂无数据")

        for student in students:
            print(student)

    elif choice == "3":

        student_id = int(input("学生ID："))

        new_name = input("新姓名：")
        new_age = int(input("新年龄："))

        update_student(
            student_id,
            new_name,
            new_age
        )

        print("修改成功")

    elif choice == "4":

        student_id = int(input("学生ID："))

        delete_student(student_id)

        print("删除成功")

    elif choice == "5":

        print("程序结束")

        break

    else:

        print("输入错误")