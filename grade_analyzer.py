
def calculate_average(marks):
    """Calculate the average of a list of marks."""
    if not marks:
        return 0

    return sum(marks) / len(marks)


def calculate_grade(average):
    """Assign a letter grade based on the average."""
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


def validate_marks(marks):
    """Check that all marks are between 0 and 100."""
    if not marks:
        raise ValueError("Marks cannot be empty.")

    for mark in marks:
        if not isinstance(mark, (int, float)):
            raise ValueError("Marks must be numeric.")

        if mark < 0 or mark > 100:
            raise ValueError("Marks must be between 0 and 100.")

    return True


def calculate_class_statistics(results):
    """Calculate overall class performance statistics."""

    if not results:
        raise ValueError("No student results available.")

    averages = [student["average"] for student in results]

    total_students = len(results)
    class_average = sum(averages) / total_students

    passed_students = sum(
        1 for student in results if student["average"] >= 60
    )

    failed_students = total_students - passed_students

    pass_percentage = (passed_students / total_students) * 100

    top_student = max(results, key=lambda student: student["average"])
    lowest_student = min(results, key=lambda student: student["average"])

    return {
        "total_students": total_students,
        "class_average": class_average,
        "passed_students": passed_students,
        "failed_students": failed_students,
        "pass_percentage": pass_percentage,
        "top_student": top_student,
        "lowest_student": lowest_student
    }
