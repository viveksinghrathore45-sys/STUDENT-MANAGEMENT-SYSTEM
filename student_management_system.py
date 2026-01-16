
students = []

def load_students():
    try:
        file  = open("Students.txt","r")
        for line in file:
            data = line.strip().split(",")
            student = {
                "id" : data[0],
                "name" : data[1],
                "age" : int(data[2]),
                "class" : data[3],
                "section": data[4],
                "marks" : int(data[5])
            }

            students.append(student)
        file.close()
    except:
        pass


def save_students():
    file = open("Students.txt","w")
    for s in students:
        line = f"{s['id']},{s['name']},{s['age']},{s['class']},{s['section']},{s['marks']}\n"
        file.write(line)
    file.close()

def is_unique_id(sid):
    for s in students:
        if s['id'] == sid:
            return False
    return True

def add_student():
    sid = input("Enter student ID: ")
    if sid == "" or not is_unique_id(sid):
        print("Invalid or duplicate ID!")
        return

    name = input("Enter student name: ")
    if name == "":
        print("Name cannot be empty")
        return

    try:
        age = int(input("Enter student age: "))
        marks = int(input("Enter student marks: "))
        if age <= 0 or marks <0 or marks >100:
            print("Invalid age or marks")
            return
    except:
        print("Age and marks must be numbers")
        return

    class_name = input("Enter student class: ")
    section = input("Enter student section: ")

    student = {
        "id":sid,
        "name":name,
        "age":age,
        "class": class_name,
        "section": section,
        "marks": marks
    }

    students.append(student)
    save_students()
    print("Students added successfully!")

def view_students():
    if len(students)==0:
        print("NO student Found! ")
        return

    for s in students:
        print("\n-----------------------------")
        print("ID",s["id"])
        print("Name",s["name"])
        print("Age",s["age"])
        print("Class",s["class"])
        print("Section",s["section"])
        print("Marks",s["marks"])

def search_students():
    key = input("Enter student ID or Name: ")
    for s in students:
        if s["id"]==key or s["name"].lower()==key.lower():
            print("\n Student found!")
            print(s)
            return
    print("Student not found!")

def update_students():
    sid = input("Enter Student Id to update: ")
    for s in students:
        if s("id")==sid:
            print("Leave blank to keep old value ")

            name = input("Enter new student name:")
            if name !="":
                s["name"] = name

            age = input("Enter new student age: ")
            if age !="":
                s["age"]=int(age)

            class_name = input("Enter new student class: ")
            if class_name!="":
                s["class"]= class_name

            section = input("Enter new student section: ")
            if section!="":
                s["section"] = section

            marks = input("Enter new student marks: ")
            if marks!="":
                s["marks"]=int(marks)

            save_students()
            print("Student updated successfully:")
            return
        print("Student not Found!")

def delete_student():
   sid = input("Enter student ID to delete")
   for s in students:
       if s["id"]==sid:
           confirm = input("Are you sure you want to delete this student? (y/n): ")
           if confirm.lower()=="y":
               students.remove(s)
               save_students()
               print("Student deleted successfully!")
           return
   print("Student Not Found")

def calculate_result():
    sid = input("Enter Student ID: ")
    for s in students:
        if s["id"]==sid:
            marks = s["marks"]
            percentage = marks

            if percentage>=90:
                grade = "A"
            elif percentage>=75:
                grade = "B"
            elif percentage>=50:
                grade = "C"
            else:
                grade = "Fail"

            print("\n--- Result ---")
            print("Name:",s["name"])
            print("Marks:",marks)
            print("Percentage:",percentage,"%")
            print("Grade:",grade)
            return

load_students()

while True:
    print("\n====== Student Management System ======")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Calculate Result")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_students()
    elif choice == "4":
        update_students()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        calculate_result()
    elif choice == "7":
        print("Program Ended.")
        break
    else:
        print("Invalid choice!")
