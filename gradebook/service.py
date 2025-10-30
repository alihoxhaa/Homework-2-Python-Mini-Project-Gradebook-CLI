"""Business logic for the gradebook."""
from __future__ import annotations

from statistics import mean
from typing import Dict, List, Optional

from . import storage, models
import logging

logger = logging.getLogger(__name__)


def _load() -> Dict:
    data = storage.load_data()
    # Ensure the expected top-level keys exist and have sensible defaults.
    data.setdefault("students", {})
    data.setdefault("courses", {})
    data.setdefault("enrollments", [])
    return data


def _save(data: Dict):
    """Save data using the storage module and return the path written to."""
    return storage.save_data(data)


def add_student(name: str) -> int:
    """Add a student and return the new student's integer id.

    Raises ValueError on invalid input (empty name).
    """
    if not name or not name.strip():
        raise ValueError("student name must not be empty")

    data = _load()
    students: Dict[str, Dict] = data["students"]

    # next id: max existing id + 1, start at 1
    existing_ids = [s.get("id", 0) for s in students.values()]
    next_id = max(existing_ids, default=0) + 1

    # use the Student model to validate and serialize
    student = models.Student(next_id, name.strip())
    students[str(next_id)] = student.to_dict()
    logger.info("Added student %s id=%s", student.name, student.id)
    _save(data)
    return next_id


def add_course(code: str, title: str) -> None:
    """Add a course identified by `code` (e.g. CS101).

    Raises ValueError if code/title invalid or course already exists.
    """
    if not code or not code.strip():
        raise ValueError("course code must not be empty")
    if not title or not title.strip():
        raise ValueError("course title must not be empty")

    code = code.strip().upper()
    data = _load()
    courses: Dict[str, Dict] = data["courses"]

    if code in courses:
        raise ValueError(f"course {code} already exists")

    course = models.Course(code, title.strip())
    courses[code] = course.to_dict()
    logger.info("Added course %s (%s)", course.code, course.title)
    _save(data)


def enroll(student_id: int, course_code: str) -> None:
    """Enroll a student in a course.

    Raises ValueError if student or course does not exist, or already enrolled.
    """
    course_code = course_code.strip().upper()
    data = _load()
    students = data["students"]
    courses = data["courses"]
    enrollments: List[Dict] = data["enrollments"]

    if str(student_id) not in students:
        raise ValueError(f"student id {student_id} not found")
    if course_code not in courses:
        raise ValueError(f"course {course_code} not found")

    # Check if already enrolled
    for e in enrollments:
        if e["student_id"] == student_id and e["course_code"] == course_code:
            raise ValueError(f"student {student_id} already enrolled in {course_code}")

    enrollment = models.Enrollment(student_id, course_code, [])
    enrollments.append(enrollment.to_dict())
    logger.info("Enrolled student %s in %s", student_id, course_code)
    _save(data)


def add_grade(student_id: int, course_code: str, grade: float) -> None:
    """Add a numeric grade (0-100) for a student's enrollment.

    Raises ValueError for invalid input or missing enrollment.
    """
    if not isinstance(grade, (int, float)):
        raise ValueError("grade must be a number")
    if not 0 <= grade <= 100:
        raise ValueError("grade must be between 0 and 100")

    course_code = course_code.strip().upper()
    data = _load()
    enrollments: List[Dict] = data["enrollments"]

    for idx, e in enumerate(enrollments):
        if e["student_id"] == student_id and e["course_code"] == course_code:
            # validate using Enrollment model
            enrollment = models.Enrollment.from_dict(e)
            enrollment.grades.append(float(grade))
            enrollments[idx] = enrollment.to_dict()
            _save(data)
            logger.info("Added grade %.2f for student %s in %s", float(grade), student_id, course_code)
            return

    raise ValueError(f"enrollment for student {student_id} in {course_code} not found")


def list_students() -> List[Dict]:
    """Return a list of student dicts sorted by name."""
    data = _load()
    students: Dict[str, Dict] = data["students"]
    # students.values is a view of dict values; make a list and sort by name
    return sorted([s for s in students.values()], key=lambda s: s["name"])  # type: ignore[index]


def list_courses() -> List[Dict]:
    """Return a list of course dicts sorted by course code."""
    data = _load()
    courses: Dict[str, Dict] = data["courses"]
    return sorted([c for c in courses.values()], key=lambda c: c["code"])  # type: ignore[index]


def list_enrollments() -> List[Dict]:
    """Return a list of enrollments with student name and course title for readability."""
    data = _load()
    students = data["students"]
    courses = data["courses"]
    enrollments = data["enrollments"]

    results = []
    for e in enrollments:
        sid = str(e["student_id"])
        student_name = students.get(sid, {}).get("name")
        course_title = courses.get(e["course_code"], {}).get("title")
        results.append(
            {
                "student_id": e["student_id"],
                "student_name": student_name,
                "course_code": e["course_code"],
                "course_title": course_title,
                "grades": list(e.get("grades", [])),
            }
        )

    # Sort by student name then course code (None sorts first naturally)
    return sorted(results, key=lambda x: (x.get("student_name") or "", x.get("course_code") or ""))


def compute_average(student_id: int, course_code: str) -> Optional[float]:
    """Compute the mean of grades for a student's course. Return None if no grades."""
    course_code = course_code.strip().upper()
    data = _load()
    for e in data["enrollments"]:
        if e["student_id"] == student_id and e["course_code"] == course_code:
            grades = e.get("grades", [])
            if not grades:
                return None
            return float(mean(grades))
    raise ValueError(f"enrollment for student {student_id} in {course_code} not found")


def compute_gpa(student_id: int) -> Optional[float]:
    """Compute a simple GPA: the mean of the course averages for the student.

    Returns None if the student has no graded courses.
    """
    data = _load()
    averages = []
    for e in data["enrollments"]:
        if e["student_id"] == student_id:
            grades = e.get("grades", [])
            if grades:
                averages.append(mean(grades))

    if not averages:
        return None
    return float(mean(averages))
