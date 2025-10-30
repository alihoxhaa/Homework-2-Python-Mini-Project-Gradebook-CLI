"""Command-line interface for the gradebook."""
from __future__ import annotations

import argparse
import sys
from typing import Optional

from gradebook import service
from gradebook import validators


def main(argv: Optional[list] = None) -> int:
    parser = argparse.ArgumentParser(prog="gradebook", description="Simple Gradebook CLI")
    subparsers = parser.add_subparsers(dest="command")

    # add-student
    p = subparsers.add_parser("add-student", help="Add a new student")
    p.add_argument("--name", required=True, help="Student full name")

    # add-course
    p = subparsers.add_parser("add-course", help="Add a new course")
    p.add_argument("--code", required=True, help="Course code, e.g. CS101")
    p.add_argument("--title", required=True, help="Course title")

    # enroll
    p = subparsers.add_parser("enroll", help="Enroll a student in a course")
    p.add_argument("--student-id", required=True, type=int, help="Student id")
    p.add_argument("--course", required=True, help="Course code")

    # add-grade
    p = subparsers.add_parser("add-grade", help="Add a grade for an enrollment")
    p.add_argument("--student-id", required=True, type=int, help="Student id")
    p.add_argument("--course", required=True, help="Course code")
    p.add_argument("--grade", required=True, type=float, help="Grade (0-100)")

    # list
    p = subparsers.add_parser("list", help="List students, courses, or enrollments")
    p.add_argument("what", choices=["students", "courses", "enrollments"], help="Which items to list")
    p.add_argument("--sort", choices=["name", "code"], help="Sort key (where applicable)")

    # avg
    p = subparsers.add_parser("avg", help="Compute average for a student's course")
    p.add_argument("--student-id", required=True, type=int, help="Student id")
    p.add_argument("--course", required=True, help="Course code")

    # gpa
    p = subparsers.add_parser("gpa", help="Compute GPA for a student")
    p.add_argument("--student-id", required=True, type=int, help="Student id")

    args = parser.parse_args(argv)
    if not args.command:
        parser.print_help()
        return 1

    try:
        if args.command == "add-student":
            name = validators.parse_name(args.name)
            sid = service.add_student(name)
            print(f"Added student {name} with id {sid}")
            return 0

        if args.command == "add-course":
            code = validators.parse_course_code(args.code)
            title = validators.parse_name(args.title)
            service.add_course(code, title)
            print(f"Added course {code} - {title}")
            return 0

        if args.command == "enroll":
            sid = validators.parse_student_id(args.student_id)
            code = validators.parse_course_code(args.course)
            service.enroll(sid, code)
            print(f"Enrolled student {sid} in {code}")
            return 0

        if args.command == "add-grade":
            sid = validators.parse_student_id(args.student_id)
            code = validators.parse_course_code(args.course)
            grade = validators.parse_grade(args.grade)
            service.add_grade(sid, code, grade)
            print(f"Added grade {grade} for student {sid} in {code}")
            return 0

        if args.command == "list":
            if args.what == "students":
                students = service.list_students()
                if args.sort == "name":
                    students = sorted(students, key=lambda s: s.get("name") or "")
                print("Students:")
                for s in students:
                    print(f"  {s.get('id')}: {s.get('name')}")
                return 0

            if args.what == "courses":
                courses = service.list_courses()
                if args.sort == "code":
                    courses = sorted(courses, key=lambda c: c.get("code") or "")
                print("Courses:")
                for c in courses:
                    print(f"  {c.get('code')}: {c.get('title')}")
                return 0

            if args.what == "enrollments":
                items = service.list_enrollments()
                print("Enrollments:")
                for e in items:
                    print(f"  student {e.get('student_id')} ({e.get('student_name')}), course {e.get('course_code')} ({e.get('course_title')}), grades={e.get('grades')}")
                return 0

        if args.command == "avg":
            sid = validators.parse_student_id(args.student_id)
            code = validators.parse_course_code(args.course)
            avg = service.compute_average(sid, code)
            if avg is None:
                print("No grades recorded for that enrollment yet.")
            else:
                print(f"Average for student {sid} in {code}: {avg:.2f}")
            return 0

        if args.command == "gpa":
            sid = validators.parse_student_id(args.student_id)
            gpa = service.compute_gpa(sid)
            if gpa is None:
                print("Student has no graded courses yet.")
            else:
                print(f"GPA for student {sid}: {gpa:.2f}")
            return 0

    except Exception as e:
        # Friendly error handling for CLI users
        print(f"Error: {e}")
        return 2

    print("Unknown command")
    return 3


if __name__ == "__main__":
    raise SystemExit(main())
