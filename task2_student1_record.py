if choice == "1":
    search_name = input("Enter name to search: ")  
    found = False
    for student in students:
        if student["name"] == search_name:
          print(student)
          found = True
    if not found :
          print("Student not found")

elif choice == "2":
     print("Thank you!")
     break
 
 else :
     print("Invalid choice")  