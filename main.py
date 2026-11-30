
import csv
from pathlib import Path

from grade_analyzer import (
    calculate_average,
    calculate_grade,
    validate_marks,
    calculate_class_statistics
)



def load_students(filename):
    """Read and validate student records from a CSV file."""
    students = []
    file_path = Path(__file__).parent / filename

    if not file_path.exists():
        raise FileNotFoundError(
            f"Student data file not found: {filename}"
        )

    with open(file_path, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        required_columns = {
            "student_id", "name", "math", "science", "english"
        }

        if not reader.fieldnames:
            raise ValueError("CSV file is empty or has no header.")

        if not required_columns.issubset(reader.fieldnames):
            raise ValueError("CSV file is missing required columns.")

        for row_number, row in enumerate(reader, start=2):
            try:
                marks = [
                    float(row["math"]),
                    float(row["science"]),
                    float(row["english"])
                ]
            except (ValueError, TypeError):
                raise ValueError(
                    f"Invalid marks in CSV row {row_number}."
                )

            validate_marks(marks)

            if not row["student_id"] or not row["name"]:
                raise ValueError(
                    f"Missing student ID or name in row {row_number}."
                )

            students.append({
                "student_id": row["student_id"],
                "name": row["name"],
                "marks": marks
            })

    if not students:
        raise ValueError("CSV contains no student records.")

    return students

def analyze_students(students):
    """Calculate average and grade for each student."""
    results = []

    for student in students:
        average = calculate_average(student["marks"])
        grade = calculate_grade(average)

        results.append({
            "student_id": student["student_id"],
            "name": student["name"],
            "average": average,
            "grade": grade
        })

    return results


def display_results(results):
    """Display student performance report."""
    print("\nSTUDENT MARK ANALYSIS REPORT")
    print("-" * 55)
    print(f"{'Name':<15}{'Average':<15}{'Grade':<10}")
    print("-" * 55)

    for student in results:
        print(
            f"{student['name']:<15}"
            f"{student['average']:<15.2f}"
            f"{student['grade']:<10}"
        )

    print("-" * 55)

    top_student = max(results, key=lambda student: student["average"])
    print(
        f"Top Performer: {top_student['name']} "
        f"({top_student['average']:.2f})"
    )

    print("\nGRADE DISTRIBUTION")
    print("-" * 30)

    grade_counts = {
        "A": 0,
        "B": 0,
        "C": 0,
        "D": 0,
        "F": 0
    }

    for student in results:
        grade_counts[student["grade"]] += 1

    for grade, count in grade_counts.items():
        print(f"Grade {grade}: {count} students")
def main():
    students = load_students("students.csv")
    results = analyze_students(students)
    display_results(results)

    statistics = calculate_class_statistics(results)

    print("\nCLASS PERFORMANCE SUMMARY")
    print("-" * 55)
    print(f"Total Students: {statistics['total_students']}")
    print(f"Class Average: {statistics['class_average']:.2f}")
    print(f"Passed: {statistics['passed_students']}")
    print(f"Failed: {statistics['failed_students']}")
    print(f"Pass Percentage: {statistics['pass_percentage']:.2f}%")
    print(f"Top Performer: {statistics['top_student']['name']}")
    print(f"Lowest Performer: {statistics['lowest_student']['name']}")


print("The file is being executed!")

if __name__ == "__main__":
    print("Running directly!")
    main()
