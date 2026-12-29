"""
Student Management System
A beginner-friendly Python command-line project.

Features:
- Add student records
- View all student records
- Search for a student by roll number
- Update a student's details
- Delete a student record

Data is stored in a local JSON file (students.json).
"""

import json
from pathlib import Path

DATA_FILE = Path("students.json")


def load_students():
    """Load student records from the JSON file."""
    if not DATA_FILE.exists():
        return {}

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        print("Could not read the data file. Starting with an empty record.")
        return {}


def save_students(students):
    """Save student records to the JSON file."""
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)


def add_student(students):
    roll_no = input("Enter roll number: ").strip()

    if not roll_no:
        print("Roll number cannot be empty.")
        return

    if roll_no in students:
        print("A student with this roll number already exists.")
        return

    name = input("Enter student name: ").strip()
    department = input("Enter department: ").strip()
    year = input("Enter year of study: ").strip()

    if not name or not department or not year:
        print("All fields are required.")
        return

    students[roll_no] = {
        "name": name,
        "department": department,
        "year": year
    }
    save_students(students)
    print("Student added successfully.")


def view_students(students):
    if not students:
        print("No student records found.")
        return

    print("\n--- Student Records ---")
    for roll_no, details in students.items():
        print(
            f"Roll No: {roll_no} | Name: {details['name']} | "
            f"Department: {details['department']} | Year: {details['year']}"
        )


def search_student(students):
    roll_no = input("Enter roll number to search: ").strip()
    student = students.get(roll_no)

    if student:
        print(f"Name: {student['name']}")
        print(f"Department: {student['department']}")
        print(f"Year: {student['year']}")
    else:
        print("Student not found.")


def update_student(students):
    roll_no = input("Enter roll number to update: ").strip()

    if roll_no not in students:
        print("Student not found.")
        return

    print("Press Enter to keep the existing value.")
    current = students[roll_no]

    name = input(f"Name [{current['name']}]: ").strip()
    department = input(f"Department [{current['department']}]: ").strip()
    year = input(f"Year [{current['year']}]: ").strip()

    if name:
        current["name"] = name
    if department:
        current["department"] = department
    if year:
        current["year"] = year

    save_students(students)
    print("Student record updated successfully.")


def delete_student(students):
    roll_no = input("Enter roll number to delete: ").strip()

    if roll_no in students:
        del students[roll_no]
        save_students(students)
        print("Student record deleted.")
    else:
        print("Student not found.")


def main():
    students = load_students()

    while True:
        print("\n===== Student Management System =====")
        print("1. Add student")
        print("2. View all students")
        print("3. Search student")
        print("4. Update student")
        print("5. Delete student")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "6":
            print("Thank you for using the Student Management System.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
