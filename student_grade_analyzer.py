<<<<<<< HEAD

# =====================================================
# STUDENT GRADE ANALYZER
# Module 01 - Week 1 Internship Project
# Developed using Python
# =====================================================

SUBJECTS = [
    "Python",
    "Java",
    "DBMS",
    "Mathematics",
    "Computer Networks"
]

PASS_MARK = 35
MAX_MARK = 100


# -----------------------------------------------------
# Function 1: Get valid student name
# -----------------------------------------------------

def get_student_name():

    while True:

        name = input("\nEnter student name: ").strip()

        if name:
            return name

        print("Error: Student name cannot be empty!")


# -----------------------------------------------------
# Function 2: Get valid marks
# -----------------------------------------------------

def get_marks(subject):

    while True:

        try:

            mark = float(input(f"Enter marks in {subject} (0-100): "))

            if 0 <= mark <= MAX_MARK:
                return mark

            else:
                print("Error: Marks must be between 0 and 100.")

        except ValueError:

            print("Invalid input! Please enter a number.")


# -----------------------------------------------------
# Function 3: Calculate grade
# -----------------------------------------------------

def calculate_grade(average):

    if average >= 90:
        return "A+"

    elif average >= 80:
        return "A"

    elif average >= 70:
        return "B"

    elif average >= 60:
        return "C"

    elif average >= 50:
        return "D"

    elif average >= 35:
        return "E"

    else:
        return "F"


# -----------------------------------------------------
# Function 4: Analyze student performance
# -----------------------------------------------------

def analyze_student():

    name = get_student_name()

    marks = {}

    print("\nEnter marks for each subject")
    print("-" * 40)

    for subject in SUBJECTS:

        marks[subject] = get_marks(subject)

    total = sum(marks.values())

    average = total / len(SUBJECTS)

    passed_subjects = 0

    for mark in marks.values():

        if mark >= PASS_MARK:
            passed_subjects += 1

    if passed_subjects == len(SUBJECTS):
        status = "PASS"

    else:
        status = "FAIL"

    grade = calculate_grade(average)

    if status == "FAIL":
        grade = "F"

    student = {

        "name": name,

        "marks": marks,

        "total": total,

        "average": average,

        "grade": grade,

        "status": status,

        "passed_subjects": passed_subjects,

        "failed_subjects": len(SUBJECTS) - passed_subjects

    }

    return student


# -----------------------------------------------------
# Function 5: Display individual student report
# -----------------------------------------------------

def display_report(student):

    print("\n")
    print("=" * 50)

    print("          STUDENT PERFORMANCE REPORT")

    print("=" * 50)

    print("Student Name :", student["name"])

    print("-" * 50)

    print("{:<25} {:<10}".format("SUBJECT", "MARKS"))

    print("-" * 50)

    for subject, mark in student["marks"].items():

        print("{:<25} {:<10}".format(subject, mark))

    print("-" * 50)

    print("Total Marks      :", student["total"])

    print("Average Marks    :", round(student["average"], 2))

    print("Grade            :", student["grade"])

    print("Result           :", student["status"])

    print("Subjects Passed  :", student["passed_subjects"])

    print("Subjects Failed  :", student["failed_subjects"])

    print("=" * 50)


# -----------------------------------------------------
# Function 6: Display class summary
# -----------------------------------------------------

def display_class_summary(students):

    print("\n")
    print("=" * 75)

    print("                     CLASS PERFORMANCE SUMMARY")

    print("=" * 75)

    print("{:<18} {:<12} {:<10} {:<10}".format(
        "NAME", "TOTAL", "AVERAGE", "RESULT"
    ))

    print("-" * 75)

    for student in students:

        print("{:<18} {:<12} {:<10.2f} {:<10}".format(

            student["name"],

            student["total"],

            student["average"],

            student["status"]

        ))

    print("-" * 75)

    total_students = len(students)

    passed = sum(
        1 for student in students
        if student["status"] == "PASS"
    )

    failed = total_students - passed

    class_average = sum(
        student["average"] for student in students
    ) / total_students

    topper = max(students, key=lambda student: student["average"])

    print("\nTotal Students :", total_students)

    print("Passed Students:", passed)

    print("Failed Students:", failed)

    print("Class Average  :", round(class_average, 2))

    print("Top Performer  :", topper["name"])

    print("Topper Average :", round(topper["average"], 2))

    print("=" * 75)


# -----------------------------------------------------
# Function 7: Save reports to a text file
# -----------------------------------------------------

def save_reports(students):

    with open("student_reports.txt", "w", encoding="utf-8") as file:

        file.write("STUDENT GRADE ANALYZER REPORT\n")

        file.write("=" * 50 + "\n")

        for student in students:

            file.write("\nStudent Name: " + student["name"] + "\n")

            for subject, mark in student["marks"].items():

                file.write(f"{subject}: {mark}\n")

            file.write(f"Total: {student['total']}\n")

            file.write(f"Average: {student['average']:.2f}\n")

            file.write(f"Grade: {student['grade']}\n")

            file.write(f"Result: {student['status']}\n")

            file.write("-" * 50 + "\n")

    print("\nReports successfully saved to student_reports.txt")


# -----------------------------------------------------
# Main Function
# -----------------------------------------------------

def main():

    students = []

    print("\n")
    print("*" * 55)

    print("             STUDENT GRADE ANALYZER")

    print("*" * 55)

    print("Welcome! Analyze student academic performance.")

    while True:

        student = analyze_student()

        students.append(student)

        display_report(student)

        choice = input(
            "\nDo you want to add another student? (yes/no): "
        ).strip().lower()

        if choice != "yes":

            break

    if students:

        display_class_summary(students)

        save_reports(students)

    print("\nThank you for using Student Grade Analyzer!")

    print("Application closed successfully.")


# -----------------------------------------------------
# Program Execution
# -----------------------------------------------------

if __name__ == "__main__":

    main()
=======

# =====================================================
# STUDENT GRADE ANALYZER
# Module 01 - Week 1 Internship Project
# Developed using Python
# =====================================================

SUBJECTS = [
    "Python",
    "Java",
    "DBMS",
    "Mathematics",
    "Computer Networks"
]

PASS_MARK = 35
MAX_MARK = 100


# -----------------------------------------------------
# Function 1: Get valid student name
# -----------------------------------------------------

def get_student_name():

    while True:

        name = input("\nEnter student name: ").strip()

        if name:
            return name

        print("Error: Student name cannot be empty!")


# -----------------------------------------------------
# Function 2: Get valid marks
# -----------------------------------------------------

def get_marks(subject):

    while True:

        try:

            mark = float(input(f"Enter marks in {subject} (0-100): "))

            if 0 <= mark <= MAX_MARK:
                return mark

            else:
                print("Error: Marks must be between 0 and 100.")

        except ValueError:

            print("Invalid input! Please enter a number.")


# -----------------------------------------------------
# Function 3: Calculate grade
# -----------------------------------------------------

def calculate_grade(average):

    if average >= 90:
        return "A+"

    elif average >= 80:
        return "A"

    elif average >= 70:
        return "B"

    elif average >= 60:
        return "C"

    elif average >= 50:
        return "D"

    elif average >= 35:
        return "E"

    else:
        return "F"


# -----------------------------------------------------
# Function 4: Analyze student performance
# -----------------------------------------------------

def analyze_student():

    name = get_student_name()

    marks = {}

    print("\nEnter marks for each subject")
    print("-" * 40)

    for subject in SUBJECTS:

        marks[subject] = get_marks(subject)

    total = sum(marks.values())

    average = total / len(SUBJECTS)

    passed_subjects = 0

    for mark in marks.values():

        if mark >= PASS_MARK:
            passed_subjects += 1

    if passed_subjects == len(SUBJECTS):
        status = "PASS"

    else:
        status = "FAIL"

    grade = calculate_grade(average)

    if status == "FAIL":
        grade = "F"

    student = {

        "name": name,

        "marks": marks,

        "total": total,

        "average": average,

        "grade": grade,

        "status": status,

        "passed_subjects": passed_subjects,

        "failed_subjects": len(SUBJECTS) - passed_subjects

    }

    return student


# -----------------------------------------------------
# Function 5: Display individual student report
# -----------------------------------------------------

def display_report(student):

    print("\n")
    print("=" * 50)

    print("          STUDENT PERFORMANCE REPORT")

    print("=" * 50)

    print("Student Name :", student["name"])

    print("-" * 50)

    print("{:<25} {:<10}".format("SUBJECT", "MARKS"))

    print("-" * 50)

    for subject, mark in student["marks"].items():

        print("{:<25} {:<10}".format(subject, mark))

    print("-" * 50)

    print("Total Marks      :", student["total"])

    print("Average Marks    :", round(student["average"], 2))

    print("Grade            :", student["grade"])

    print("Result           :", student["status"])

    print("Subjects Passed  :", student["passed_subjects"])

    print("Subjects Failed  :", student["failed_subjects"])

    print("=" * 50)


# -----------------------------------------------------
# Function 6: Display class summary
# -----------------------------------------------------

def display_class_summary(students):

    print("\n")
    print("=" * 75)

    print("                     CLASS PERFORMANCE SUMMARY")

    print("=" * 75)

    print("{:<18} {:<12} {:<10} {:<10}".format(
        "NAME", "TOTAL", "AVERAGE", "RESULT"
    ))

    print("-" * 75)

    for student in students:

        print("{:<18} {:<12} {:<10.2f} {:<10}".format(

            student["name"],

            student["total"],

            student["average"],

            student["status"]

        ))

    print("-" * 75)

    total_students = len(students)

    passed = sum(
        1 for student in students
        if student["status"] == "PASS"
    )

    failed = total_students - passed

    class_average = sum(
        student["average"] for student in students
    ) / total_students

    topper = max(students, key=lambda student: student["average"])

    print("\nTotal Students :", total_students)

    print("Passed Students:", passed)

    print("Failed Students:", failed)

    print("Class Average  :", round(class_average, 2))

    print("Top Performer  :", topper["name"])

    print("Topper Average :", round(topper["average"], 2))

    print("=" * 75)


# -----------------------------------------------------
# Function 7: Save reports to a text file
# -----------------------------------------------------

def save_reports(students):

    with open("student_reports.txt", "w", encoding="utf-8") as file:

        file.write("STUDENT GRADE ANALYZER REPORT\n")

        file.write("=" * 50 + "\n")

        for student in students:

            file.write("\nStudent Name: " + student["name"] + "\n")

            for subject, mark in student["marks"].items():

                file.write(f"{subject}: {mark}\n")

            file.write(f"Total: {student['total']}\n")

            file.write(f"Average: {student['average']:.2f}\n")

            file.write(f"Grade: {student['grade']}\n")

            file.write(f"Result: {student['status']}\n")

            file.write("-" * 50 + "\n")

    print("\nReports successfully saved to student_reports.txt")


# -----------------------------------------------------
# Main Function
# -----------------------------------------------------

def main():

    students = []

    print("\n")
    print("*" * 55)

    print("             STUDENT GRADE ANALYZER")

    print("*" * 55)

    print("Welcome! Analyze student academic performance.")

    while True:

        student = analyze_student()

        students.append(student)

        display_report(student)

        choice = input(
            "\nDo you want to add another student? (yes/no): "
        ).strip().lower()

        if choice != "yes":

            break

    if students:

        display_class_summary(students)

        save_reports(students)

    print("\nThank you for using Student Grade Analyzer!")

    print("Application closed successfully.")


# -----------------------------------------------------
# Program Execution
# -----------------------------------------------------

if __name__ == "__main__":

    main()
>>>>>>> 0558d2d638c5b69fce0ee7e90a290c3f9b21bc56
