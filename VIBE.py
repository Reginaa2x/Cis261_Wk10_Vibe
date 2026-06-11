# Regina Partee
# CIS261
# WK10 VIBE Coding

import os

FILE_NAME = "student_grades.txt"


def load_records(filename):
    records = []

    if not os.path.exists(filename):
        return records

    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()

                if not line:
                    continue

                parts = line.split("|")

                if len(parts) != 7:
                    continue

                name, student_id, test1, test2, test3, average, grade = parts

                records.append({
                    "name": name,
                    "id": student_id,
                    "test1": float(test1),
                    "test2": float(test2),
                    "test3": float(test3),
                    "average": float(average),
                    "grade": grade
                })

    except IOError:
        print("Error loading student records.")

    return records


def save_records(records, filename):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for record in records:
                file.write(
                    f"{record['name']}|{record['id']}|"
                    f"{record['test1']:.2f}|{record['test2']:.2f}|{record['test3']:.2f}|"
                    f"{record['average']:.2f}|{record['grade']}\n"
                )

        print(f"Saved {len(records)} student record(s) to file.")

    except IOError:
        print("Error saving student records.")


def calculate_average(test1, test2, test3):
    return (test1 + test2 + test3) / 3


def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


def get_score(test_number):
    while True:
        score = input(f"Enter Test {test_number} score: ").strip()

        if score.upper() == "ESC":
            return "ESC"

        try:
            score = float(score)

            if 0 <= score <= 100:
                return score
            else:
                print("Score must be between 0 and 100.")

        except ValueError:
            print("Invalid input. Please enter a number.")


def add_student(records):
    print("\nADD NEW STUDENT")
    print("=" * 50)

    name = input("Enter student name: ").strip()
    if name.upper() == "ESC":
        return

    student_id = input("Enter student ID: ").strip()
    if student_id.upper() == "ESC":
        return

    test1 = get_score(1)
    if test1 == "ESC":
        return

    test2 = get_score(2)
    if test2 == "ESC":
        return

    test3 = get_score(3)
    if test3 == "ESC":
        return

    average = calculate_average(test1, test2, test3)
    grade = calculate_grade(average)

    student = {
        "name": name,
        "id": student_id,
        "test1": test1,
        "test2": test2,
        "test3": test3,
        "average": average,
        "grade": grade
    }

    records.append(student)

    print(f"\nAdded student: {name} (ID: {student_id})")
    print(f"Average: {average:.2f} | Grade: {grade}")


def display_students(records):
    print("\nALL STUDENT RECORDS")
    print("=" * 80)

    if not records:
        print("No student records found.")
        return

    print(f"{'Name':<20}{'ID':<10}{'Test 1':<10}{'Test 2':<10}{'Test 3':<10}{'Average':<10}{'Grade':<10}")
    print("-" * 80)

    for student in records:
        print(
            f"{student['name']:<20}"
            f"{student['id']:<10}"
            f"{student['test1']:<10.2f}"
            f"{student['test2']:<10.2f}"
            f"{student['test3']:<10.2f}"
            f"{student['average']:<10.2f}"
            f"{student['grade']:<10}"
        )

    print(f"\nTotal students: {len(records)}")


def search_student(records):
    print("\nSEARCH STUDENT")
    print("=" * 50)

    search_name = input("Enter student name to search: ").strip()

    if search_name.upper() == "ESC":
        return

    found = False

    for student in records:
        if search_name.lower() in student["name"].lower():
            print("\nFound student:")
            print(f"Name: {student['name']}")
            print(f"ID: {student['id']}")
            print(f"Test 1: {student['test1']:.2f}")
            print(f"Test 2: {student['test2']:.2f}")
            print(f"Test 3: {student['test3']:.2f}")
            print(f"Average: {student['average']:.2f}")
            print(f"Grade: {student['grade']}")
            found = True

    if not found:
        print(f"No student found with name: {search_name}")


def display_statistics(records):
    print("\nCLASS STATISTICS")
    print("=" * 50)

    if not records:
        print("No student records available.")
        return

    class_average = sum(student["average"] for student in records) / len(records)
    highest_student = max(records, key=lambda student: student["average"])
    lowest_student = min(records, key=lambda student: student["average"])

    print(f"Class Average: {class_average:.2f}")
    print(f"Highest Average: {highest_student['average']:.2f} ({highest_student['name']})")
    print(f"Lowest Average: {lowest_student['average']:.2f} ({lowest_student['name']})")

    grade_distribution = {}

    for student in records:
        grade = student["grade"]
        grade_distribution[grade] = grade_distribution.get(grade, 0) + 1

    print("\nGrade Distribution:")
    for grade in sorted(grade_distribution):
        print(f"{grade}: {grade_distribution[grade]} student(s)")


def display_menu():
    print("\nSTUDENT GRADE CALCULATOR")
    print("=" * 50)
    print("1. Add New Student")
    print("2. Display All Students")
    print("3. Search Student by Name")
    print("4. View Class Statistics")
    print("5. Save and Exit")
    print("You may also type ESC to exit.")
    print("=" * 50)


def main():
    records = load_records(FILE_NAME)

    print("WELCOME TO STUDENT GRADE CALCULATOR")

    while True:
        display_menu()

        choice = input("Select an option (1-5) or press ESC to exit: ").strip()

        if choice.upper() == "ESC" or choice == "5":
            print("\nSaving records...")
            save_records(records, FILE_NAME)
            print("Thank you for using Student Grade Calculator!")
            break

        elif choice == "1":
            add_student(records)

        elif choice == "2":
            display_students(records)

        elif choice == "3":
            search_student(records)

        elif choice == "4":
            display_statistics(records)

        else:
            print("Invalid option. Please select 1, 2, 3, 4, 5, or ESC.")


if __name__ == "__main__":
    main()
