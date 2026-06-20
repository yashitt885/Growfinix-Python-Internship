students = []
while True:
    print("\n1.Add Student")
    print("2.View Students")
    print("3.Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        name = input("Enter student name: ")
        branch = input("Enter branch: ")
        student = {
            "name": name,
            "branch": branch
        }
        students.append(student)