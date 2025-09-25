# Data structure to store student records
students = {}
next_id = 1  # For unique student ID

# ---------------- Functions ----------------

def new_admission():
    global next_id
    print("\n--- New Admission ---")
    name = input("Enter Student Name: ")
    
    try:
        age = int(input("Enter Age: "))
    except:
        print("Invalid age input.")
        return
    if age < 5 or age > 18:
        print("Age must be between 5 and 18.")
        return

    try:
        student_class = int(input("Enter Class (1-12): "))
    except:
        print("Invalid class input.")
        return
    if student_class < 1 or student_class > 12:
        print("Class must be between 1 and 12.")
        return

    mobile = input("Enter Guardian Mobile Number: ")
    if len(mobile) != 10 or not mobile.isdigit():
        print("Mobile number must be exactly 10 digits.")
        return

    student_id = f"S{next_id}"
    next_id += 1

    students[student_id] = {
        "name": name,
        "age": age,
        "class": student_class,
        "mobile": mobile
    }
    print(f"Admission successful. Student ID: {student_id}")


def view_student():
    print("\n--- View Student Details ---")
    student_id = input("Enter Student ID: ")
    if student_id in students:
        student = students[student_id]
        print(f"Name: {student['name']}")
        print(f"Age: {student['age']}")
        print(f"Class: {student['class']}")
        print(f"Guardian Mobile: {student['mobile']}")
    else:
        print("Student not found.")


def update_student():
    print("\n--- Update Student Info ---")
    student_id = input("Enter Student ID: ")
    if student_id not in students:
        print("Student not found.")
        return

    print("1. Update Mobile Number")
    print("2. Update Class")
    choice = input("Enter choice (1/2): ")

    if choice == '1':
        mobile = input("Enter new Mobile Number: ")
        if len(mobile) != 10 or not mobile.isdigit():
            print("Mobile number must be exactly 10 digits.")
        else:
            students[student_id]['mobile'] = mobile
            print("Mobile number updated successfully.")

    elif choice == '2':
        try:
            student_class = int(input("Enter new Class (1-12): "))
            if student_class < 1 or student_class > 12:
                print("Class must be between 1 and 12.")
            else:
                students[student_id]['class'] = student_class
                print("Class updated successfully.")
        except:
            print("Invalid class input.")
    else:
        print("Invalid choice.")


def remove_student():
    print("\n--- Remove Student Record ---")
    student_id = input("Enter Student ID: ")
    if student_id in students:
        del students[student_id]
        print("Student record removed successfully.")
    else:
        print("Student not found.")


# ---------------- Main Program ----------------

while True:
    print("\n====== School Management System ======")
    print("1. New Admission")
    print("2. View Student Details")
    print("3. Update Student Info")
    print("4. Remove Student Record")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == '1':
        new_admission()
    elif choice == '2':
        view_student()
    elif choice == '3':
        update_student()
    elif choice == '4':
        remove_student()
    elif choice == '5':
        print("Exiting... Thank you!")
        break
    else:
        print("Invalid choice. Please try again.")
