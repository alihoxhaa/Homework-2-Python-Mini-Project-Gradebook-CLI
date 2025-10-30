"""Models for gradebook data."""

class Student:

    def __init__(self, id: int, name: str):
        if not name:
            raise ValueError("name can't be empty")
        self.id = int(id)
        self.name = str(name)

    def __str__(self):
        return f"Student(id={self.id}, name={self.name})"

    def to_dict(self) -> dict:
        return {"id": int(self.id), "name": str(self.name)}

    @classmethod
    def from_dict(cls, data: dict) -> "Student":
        # Convert id to int if needed
        sid = data.get("id")
        try:
            sid = int(sid)
        except Exception:
            raise ValueError("student id must be an integer")
        name = data.get("name")
        return cls(sid, name)

class Course:

    def __init__(self, code: str, title: str):
        if not title:
            raise ValueError("title can't be empty")
        self.code = str(code)
        self.title = str(title)

    def __str__(self):
        return f"Course(code={self.code}, title={self.title})"

    def to_dict(self) -> dict:
        return {"code": str(self.code), "title": str(self.title)}

    @classmethod
    def from_dict(cls, data: dict) -> "Course":
        code = data.get("code")
        title = data.get("title")
        return cls(code, title)

class Enrollment:
    """Student's course enrollment with grades (0-100)."""

    def __init__(self, student_id: int, course_code: str, grades: list):
        if not course_code:
            raise ValueError("course code can't be empty")
        for i in grades:
            if not 0 <= i <= 100:
                raise ValueError("grades must be 0-100")
        self.student_id = int(student_id)
        self.course_code = str(course_code)
        self.grades = [float(g) for g in grades]

    def __str__(self):
        return f"Enrollment(student_id={self.student_id}, course_code={self.course_code}, grades={self.grades})"

    def to_dict(self) -> dict:
        """Return a JSON-serializable dict for this enrollment."""
        return {
            "student_id": int(self.student_id),
            "course_code": str(self.course_code),
            "grades": [float(g) for g in self.grades],
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Enrollment":
        """Create an Enrollment from a dict, validating ids and grades."""
        sid = data.get("student_id")
        try:
            sid = int(sid)
        except Exception:
            raise ValueError("student_id must be an integer")
        course_code = data.get("course_code")
        grades = data.get("grades") or []
        if not isinstance(grades, list):
            raise ValueError("grades must be a list")
        # Convert/validate numeric grades
        clean_grades = []
        for g in grades:
            try:
                gf = float(g)
            except Exception:
                raise ValueError("each grade must be a number")
            if not 0 <= gf <= 100:
                raise ValueError("grades must be 0-100")
            clean_grades.append(gf)
        return cls(sid, course_code, clean_grades)