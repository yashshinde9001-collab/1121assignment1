"""Student Record and Academic Management System
Educational console prototype. Records remain in memory until the program exits.
"""

def read_number(prompt, minimum, maximum):
    """Read a number within an inclusive range, retrying invalid entries."""
    while True:
        try:
            value = float(input(prompt))
            if minimum <= value <= maximum:
                return value
            print(f"Enter a value from {minimum} to {maximum}.")
        except ValueError:
            print("Enter a valid number.")

def read_positive_integer(prompt):
    """Read a positive whole number, retrying invalid entries."""
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Enter a positive whole number.")
        except ValueError:
            print("Enter a whole number.")

def calculate_average(marks):
    """Return the arithmetic mean; reject an empty list."""
    if not marks:
        raise ValueError("At least one mark is required.")
    return sum(marks) / len(marks)

def calculate_grade(average):
    """Example grade scale; confirm official bands before real use."""
    if average >= 80:
        return "A"
    if average >= 70:
        return "B"
    if average >= 60:
        return "C"
    if average >= 50:
        return "D"
    return "F"

def add_student(records):
    """Collect and validate a student, then store it by unique roll number."""
    roll_no = input("Roll number: ").strip()
    if not roll_no:
        print("Roll number cannot be blank.")
        return
    if roll_no in records:
        print("That roll number already exists.")
        return

    name = input("Student name: ").strip()
    if not name:
        print("Name cannot be blank.")
        return

    department = input("Department: ").strip()
    if not department:
        print("Department cannot be blank.")
        return

    semester = read_positive_integer("Semester number: ")
    subject_count = read_positive_integer("Number of subjects: ")

    marks = []
    for index in range(subject_count):
        prompt = f"Mark for subject {index + 1} (0-100): "
        marks.append(read_number(prompt, 0, 100))

    attendance = read_number("Attendance percentage (0-100): ", 0, 100)
    records[roll_no] = {
        "name": name,
        "department": department,
        "semester": semester,
        "marks": marks,
        "attendance": attendance,
    }
    print("Student record added successfully.")

def display_student(roll_no, student):
    """Print one student's details, calculated average, and grade."""
    average = calculate_average(student["marks"])
    print("-" * 52)
    print(f"Roll number : {roll_no}")
    print(f"Name        : {student['name']}")
    print(f"Department  : {student['department']}")
    print(f"Semester    : {student['semester']}")
    print(f"Marks       : {student['marks']}")
    print(f"Attendance  : {student['attendance']:.1f}%")
    print(f"Average     : {average:.2f}")
    print(f"Grade       : {calculate_grade(average)}")

def display_all(records):
    """Display all records, or a message when no records exist."""
    if not records:
        print("No student records are available.")
        return

    for roll_no, student in records.items():
        display_student(roll_no, student)

def search_student(records):
    """Find and display a record using its roll number."""
    roll_no = input("Enter roll number to search: ").strip()
    student = records.get(roll_no)
    if student is None:
        print("Record not found.")
        return
    display_student(roll_no, student)

def calculate_student_result(records):
    """Show the selected student's calculated average and grade."""
    roll_no = input("Enter roll number: ").strip()
    student = records.get(roll_no)
    if student is None:
        print("Record not found.")
        return
    average = calculate_average(student["marks"])
    print(f"Average marks: {average:.2f}")
    print(f"Grade: {calculate_grade(average)}")

def main():
    """Run the menu until the user selects Exit."""
    records = {}

    while True:
        print("\nSTUDENT RECORD AND ACADEMIC MANAGEMENT SYSTEM")
        print("1. Add student")
        print("2. Display all students")
        print("3. Search student")
        print("4. Calculate average and grade")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()
        if choice == "1":
            add_student(records)
        elif choice == "2":
            display_all(records)
        elif choice == "3":
            search_student(records)
        elif choice == "4":
            calculate_student_result(records)
        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 5.")

if __name__ == "__main__":
    main()
