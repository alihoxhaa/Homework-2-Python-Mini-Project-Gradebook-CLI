"""Input validation helpers."""
from __future__ import annotations

from typing import Union


def parse_grade(value: Union[str, int, float]) -> float:
    """Parse and validate a grade value (0-100).

    Accepts strings or numbers. Raises ValueError if invalid.
    """
    if isinstance(value, str):
        value = value.strip()
        if value == "":
            raise ValueError("grade must not be empty")
        try:
            g = float(value)
        except ValueError:
            raise ValueError("grade must be a number")
    elif isinstance(value, (int, float)):
        g = float(value)
    else:
        raise ValueError("grade must be a number")

    if not 0 <= g <= 100:
        raise ValueError("grade must be between 0 and 100")
    return g


def parse_student_id(value: Union[str, int]) -> int:
    """Parse and validate a student id (integer > 0)."""
    if isinstance(value, str):
        value = value.strip()
        if value == "":
            raise ValueError("student id must not be empty")
        try:
            sid = int(value)
        except ValueError:
            raise ValueError("student id must be an integer")
    elif isinstance(value, int):
        sid = value
    else:
        raise ValueError("student id must be an integer")

    if sid <= 0:
        raise ValueError("student id must be > 0")
    return sid


def parse_course_code(value: str) -> str:
    """Normalize and validate a course code (non-empty)."""
    if not isinstance(value, str):
        raise ValueError("course code must be a string")
    code = value.strip().upper()
    if not code:
        raise ValueError("course code must not be empty")
    return code


def parse_name(value: str) -> str:
    """Validate a student or course name/title (non-empty string)."""
    if not isinstance(value, str):
        raise ValueError("name must be a string")
    name = value.strip()
    if not name:
        raise ValueError("name must not be empty")
    return name
