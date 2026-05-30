student = {}

while True:
    print("\n-----STUDENT MANAGER APP-----")
    print("1. ADD STUDENT")
    print("2. View student")
    print("3. check result")
    print("4. exit")
    
    choice = input("Enter your choice: ")
    
    #add student
    if choice == "1":
        name = input("Enter student name: ")
        marks = int(input("Enter marks: "))
        student[name] = marks
        print(f"{name} Sucessfully added!")
    #view student
    elif choice == "2":
        if not student:
            print("no student found!")
        else:
            for name, marks in student.items():
                print(name, ":", marks)
    #check result
    elif choice == "3":
        name = input("enter student name: ")
        if name in student:
            marks = student[name]
            if marks >= 40:
                print("pass")
            else:
                print("fail")
        else:
            print("student not found!")
    elif choice == "4":
        print("exiting....")
    else:
        print("invalid input")
                

        