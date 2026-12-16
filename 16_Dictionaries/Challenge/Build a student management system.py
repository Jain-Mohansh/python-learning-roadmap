# Build a student management system

students = {}

while True:
    print("\n1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == '1':
        try:
            roll = int(input("Enter Roll Number: "))
        except ValueError:
            print("Enter a valid roll number.")
            continue
        if roll in students:
            print("Roll number already exists!")
            continue
        name = input("Enter Student Name: ")
        try:
            marks = float(input("Enter Marks: "))
        except ValueError:
            print("Enter valid marks.")
            continue

        students[roll] = {
            "name": name,
            "marks": marks
        }

        print("Student added successfully!")

    elif choice == '2':
        for roll, details in students.items():
            print("Roll Number:", roll)
            print("Name:", details["name"])
            print("Marks:", details["marks"])

    elif choice == '3':
        try:
            roll = int(input("Enter Roll Number: "))
        except ValueError:
            print("Enter a valid roll number.")
            continue

        if roll in students:
            print("Name:", students[roll]["name"])
            print("Marks:", students[roll]["marks"])
        else:
            print("Student not found!")

    elif choice == '4':
        print("Exiting Student Management System.")
        break

    else:
        print("Invalid choice!")
