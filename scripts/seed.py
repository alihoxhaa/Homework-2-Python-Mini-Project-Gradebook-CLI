"""Seed script to populate sample gradebook data.

Run from project root: python scripts/seed.py
"""
from __future__ import annotations

from gradebook import service, storage


def main() -> None:
    print("Seeding sample gradebook data...")

    # Students
    try:
        alice_id = service.add_student("Arta Beqiri")
    except Exception:
        # If already exists, try to find existing id by listing
        students = service.list_students()
        alice = next((s for s in students if s.get("name") == "Arta Beqiri"), None)
        alice_id = alice.get("id") if alice else None

    try:
        bob_id = service.add_student("Besnik Krasniqi")
    except Exception:
        students = service.list_students()
        bob = next((s for s in students if s.get("name") == "Besnik Krasniqi"), None)
        bob_id = bob.get("id") if bob else None

    try:
        carol_id = service.add_student("Drita Hoxha")
    except Exception:
        students = service.list_students()
        carol = next((s for s in students if s.get("name") == "Drita Hoxha"), None)
        carol_id = carol.get("id") if carol else None

    # Courses
    try:
        service.add_course("CS101", "Intro to Computer Science")
    except Exception:
        pass

    try:
        service.add_course("MATH200", "Discrete Math")
    except Exception:
        pass

    # Enrollments
    if alice_id:
        try:
            service.enroll(alice_id, "CS101")
        except Exception:
            pass
        try:
            service.enroll(alice_id, "MATH200")
        except Exception:
            pass

    if bob_id:
        try:
            service.enroll(bob_id, "CS101")
        except Exception:
            pass

    # Add some grades
    if alice_id:
        try:
            service.add_grade(alice_id, "CS101", 95)
            service.add_grade(alice_id, "CS101", 88)
            service.add_grade(alice_id, "MATH200", 78)
        except Exception:
            pass

    if bob_id:
        try:
            service.add_grade(bob_id, "CS101", 85)
        except Exception:
            pass

    print("Seeding complete.")
    print(f"Data saved to: {storage._default_path()}" )


if __name__ == "__main__":
    main()
