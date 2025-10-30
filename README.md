# Gradebook CLI (Homework #2)

> Small, beginner-friendly gradebook CLI written for the Homework #2 assignment.

This repository contains a tiny Python package `gradebook` that provides simple
models, persistence (JSON), service/business logic, and a small CLI to manage
students, courses, enrollments and grades.

---

## Quick setup (Windows PowerShell)

1. Make sure you have Python 3.8+ installed and on your PATH.

2. Create and activate a virtual environment (recommended):

```powershell
# from project root (where README.md lives)
python -m venv .venv
.\\.venv\\Scripts\\Activate
```

3. There are no external dependencies for this project (standard library only).

---

## Files of interest

- `gradebook/` - package source
  - `models.py` — Student, Course, Enrollment classes with simple validation
  - `storage.py` — JSON-backed persistence (default: `data/gradebook.json`)
  - `service.py` — business logic functions (add_student, enroll, add_grade, etc.)
  - `validators.py` — small input validation helpers used by the CLI
- `main.py` — CLI entry point (argparse-based)
- `scripts/seed.py` — sample data seeder (creates students/courses/enrollments/grades)
- `tests/test_service.py` — unit tests (unittest)

Logs are written to `logs/app.log` (created by the package init). Data is
stored at `data/gradebook.json` by default.

---

## How to run the seed script

Populate the project with example data (creates students/courses/enrollments/grades):

```powershell
python .\\scripts\\seed.py
```

Expected output (example):

```text
Seeding sample gradebook data...
Seeding complete.
Data saved to: C:\\path\\to\\project\\data\\gradebook.json
```

---

## CLI usage (examples)

Run the CLI from project root. Examples (PowerShell):

- Add a student
```powershell
python .\\main.py add-student --name "Alice Smith"
# Example output: Nice — added Alice Smith (id 1).
```

- Add a course
```powershell
python .\\main.py add-course --code CS101 --title "Intro to CS"
# Example output: Sweet — course CS101 (Intro to CS) added.
```

- Enroll a student and add a grade
```powershell
python .\\main.py enroll --student-id 1 --course CS101
python .\\main.py add-grade --student-id 1 --course CS101 --grade 95
# Example output: Got it — added 95.0 for student 1 in CS101.
```

- List students/courses/enrollments
```powershell
python .\\main.py list students
python .\\main.py list courses
python .\\main.py list enrollments
```

- Compute an average or GPA
```powershell
python .\\main.py avg --student-id 1 --course CS101
python .\\main.py gpa --student-id 1
```

The CLI prints friendly messages. If input is invalid the CLI shows a short
error message (and the error is logged).

---

## Run unit tests

Tests use the standard library `unittest`. Run the service tests with:

```powershell
python -m unittest -v tests/test_service.py
```

---

## Design decisions & limitations

- Simplicity first: The code is intentionally simple and readable for an
  intern. It favors clarity over advanced robustness (fewer moving parts).

- Storage format: Data is stored as JSON at `data/gradebook.json`. The
  persistence layer expects a top-level object with `students`, `courses`,
  and `enrollments` keys. The `models` module provides `to_dict`/`from_dict`
  helpers to keep validation and serialization consistent.

- No concurrent access protection: The storage implementation writes the
  file directly and does not provide file locking. Concurrent writers could
  corrupt the file. For a production system you would add locking or use a
  database.

- Simple GPA calculation: GPA is a plain mean of course averages (no
  weighting, rounding or grade-to-point conversion). That's sufficient for
  the homework but not for real grading systems.

- Minimal dependencies: The project uses only the Python standard library to
  keep setup easy. If you later want better JSON schema validation, add
  `jsonschema` and validate on load/save.

- Logging: Simple package-level logging writes INFO/ERROR to `logs/app.log`.
  CLI errors are also printed to the console. You can expand logging to
  include more context or different handlers.

---

If you want, I can now:

- Add more unit tests (validators & models).
- Make the seed script idempotent and return created object IDs as JSON.
- Improve persistence to use a safe atomic write (tmp + rename) if you want
  extra safety against partial writes.

Thanks — tell me which of the above you want next and I'll implement it.
