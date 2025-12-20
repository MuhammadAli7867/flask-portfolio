student = {}

def add_student():
    roll  =   input("Enter Roll No: ")
    name  =   input("Enter Name: ")
    marks =   int(input("Enter Marks: "))
    student[roll] = {"name":name,
                      "marks":marks}
    print("Student Added Sucessfully")

def view_student():
    if not student:
        print("Student Not Found")
    else:
        for roll,data in student.items():
          print("Roll No:",roll,
                 "Name:",data["name"], 
                 "Marks:",data["marks"])

def update_marks():
    roll = (input("Enter Student Roll To Update Marks: "))
    if roll in student:
        new_marks = int(input("Enter New Marks: "))
        student[roll]["marks"] = new_marks
        print("Marks Updated")
    else:
        print("Student Not Found: ")

def delete_student():
    roll = input("Enter Roll No To Delete: ")
    if roll in student:
        del student[roll]
        print("Student Deleted Sucessfully")
    else:
        print("Student Not Found")


while True:

    print("\n-----Student Management System-----")
    print("1. Add Student")
    print("2. View Student")
    print("3. Update Marks")
    print("4. Delete Student")
    print("5. EXIT")

    choice = input("Choose Option (1-5): ")
    
    if choice == "1":
        add_student()
    elif choice == "2":
        view_student()
    elif choice == "3":
        update_marks()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        print("System Closed")
        break
    else:
        print("Invalid Choice")




