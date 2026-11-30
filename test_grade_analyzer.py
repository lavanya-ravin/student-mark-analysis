from main import load_students
from pathlib import Path
import pytest

from grade_analyzer import (
    calculate_average,
    calculate_grade,
    validate_marks,
    calculate_class_statistics
)


def test_calculate_average():
    assert calculate_average([80, 90, 100]) == 90
    assert calculate_average([]) == 0


def test_calculate_grade():
    assert calculate_grade(95) == "A"
    assert calculate_grade(85) == "B"
    assert calculate_grade(75) == "C"
    assert calculate_grade(65) == "D"
    assert calculate_grade(45) == "F"


def test_validate_marks():
    assert validate_marks([80, 90, 100]) is True


def test_validate_marks_empty():
    with pytest.raises(ValueError):
        validate_marks([])


def test_validate_marks_out_of_range():
    with pytest.raises(ValueError):
        validate_marks([80, 110])


def test_validate_marks_non_numeric():
    with pytest.raises(ValueError):
        validate_marks([80, "A"])


def test_calculate_class_statistics():
    results = [
        {"name": "Olivia", "average": 90},
        {"name": "Ahmed", "average": 50},
        {"name": "Sophia", "average": 70}
    ]

    stats = calculate_class_statistics(results)

    assert stats["total_students"] == 3
    assert stats["class_average"] == 70
    assert stats["passed_students"] == 2
    assert stats["failed_students"] == 1
    assert stats["pass_percentage"] == pytest.approx(66.67, rel=0.01)
    assert stats["top_student"]["name"] == "Olivia"
    assert stats["lowest_student"]["name"] == "Ahmed"


def test_class_statistics_empty():
    with pytest.raises(ValueError):
        calculate_class_statistics([])

def test_calculate_average_decimal():
    assert calculate_average([80, 85, 90]) == 85


def test_calculate_grade_boundary():
    assert calculate_grade(90) == "A"
    assert calculate_grade(80) == "B"
    assert calculate_grade(70) == "C"
    assert calculate_grade(60) == "D"


def test_calculate_class_statistics_all_pass():
    results = [
        {"name": "Olivia", "average": 90},
        {"name": "Ahmed", "average": 80}
    ]

    stats = calculate_class_statistics(results)

    assert stats["passed_students"] == 2
    assert stats["failed_students"] == 0
    assert stats["pass_percentage"] == 100

def test_load_students_missing_file():
    with pytest.raises(FileNotFoundError):
        load_students("wrong_file.csv")


def test_load_students_valid_file():
    students = load_students("students.csv")

    assert len(students) == 20
    assert students[0]["name"] == "Olivia"
    assert students[0]["marks"] == [92.0, 88.0, 95.0]


def test_load_students_invalid_marks(tmp_path):
    csv_file = tmp_path / "invalid_students.csv"

    csv_file.write_text(
        "student_id,name,math,science,english\n"
        "101,Olivia,ABC,88,95\n",
        encoding="utf-8"
    )

    with pytest.raises(ValueError, match="Invalid marks"):
        load_students(str(csv_file))