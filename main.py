import sys

# 自动检测当前分支，根据分支导入对应的 service 模块
try:
    import subprocess

    # 获取当前 git 分支
    branch_name = (
        subprocess.check_output(["git", "rev-parse", "--abbrev-ref", "HEAD"])
        .decode("utf-8")
        .strip()
    )
except Exception:
    branch_name = "main"

# 根据分支选择导入的模块
if branch_name == "feat/新增学生":
    from service_add import add_student
elif branch_name == "feat/查询学生":
    from service_query import query_student
elif branch_name == "feat/修改学生":
    from service_update import update_student
elif branch_name == "feat/删除学生":
    from service_delete import delete_student
else:
    print("当前分支没有对应的功能模块，请切换到功能分支运行")
    sys.exit(1)

def main():
    while True:
        print("\n=== 学生管理系统 ===")
        if branch_name == "feat/新增学生":
            print("1. 新增学生")
        elif branch_name == "feat/查询学生":
            print("1. 查询学生")
        elif branch_name == "feat/修改学生":
            print("1. 修改学生")
        elif branch_name == "feat/删除学生":
            print("1. 删除学生")
        print("0. 退出")

        choice = input("请选择功能: ").strip()
        if choice == "0":
            break

        if branch_name == "feat/新增学生" and choice == "1":
            name = input("请输入学生姓名: ")
            age = int(input("请输入学生年龄: "))
            add_student(name, age)
            print("新增成功")

        elif branch_name == "feat/查询学生" and choice == "1":
            sid = int(input("请输入学生ID: "))
            student = query_student(sid)
            if student:
                print(f"ID: {student['id']}, 姓名: {student['name']}, 年龄: {student['age']}")
            else:
                print("未找到学生")

        elif branch_name == "feat/修改学生" and choice == "1":
            sid = int(input("请输入学生ID: "))
            name = input("请输入新姓名(留空不修改): ").strip() or None
            age_input = input("请输入新年龄(留空不修改): ").strip()
            age = int(age_input) if age_input else None
            if update_student(sid, name, age):
                print("修改成功")
            else:
                print("未找到学生或未修改")

        elif branch_name == "feat/删除学生" and choice == "1":
            sid = int(input("请输入学生ID: "))
            if delete_student(sid):
                print("删除成功")
            else:
                print("未找到学生")

        else:
            print("无效选项，请重新选择")


if __name__ == "__main__":
    main()