import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch

import gradebook.service as service
import gradebook.storage as storage


class ServiceTests(unittest.TestCase):
    def setUp(self):
        # Create a temporary directory and patch the storage default path so
        # tests don't touch the user's real data file.
        self.tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmpdir.cleanup)
        self.data_file = Path(self.tmpdir.name) / "data" / "gradebook.json"
        self.data_file.parent.mkdir(parents=True, exist_ok=True)

        self.patcher = patch("gradebook.storage._default_path", return_value=self.data_file)
        self.patcher.start()
        self.addCleanup(self.patcher.stop)

    def test_add_student_creates_student(self):
        sid = service.add_student("Arta")
        self.assertEqual(sid, 1)

        data = storage.load_data()
        self.assertIn("students", data)
        self.assertIn(str(sid), data["students"])
        self.assertEqual(data["students"][str(sid)]["name"], "Arta")

    def test_add_grade_and_compute_average(self):
        sid = service.add_student("Besnik")
        service.add_course("CS101", "Intro")
        service.enroll(sid, "CS101")
        service.add_grade(sid, "CS101", 90)
        service.add_grade(sid, "CS101", 80)

        avg = service.compute_average(sid, "CS101")
        self.assertAlmostEqual(avg, 85.0)

    def test_add_grade_unenrolled_raises(self):
        sid = service.add_student("Drita")
        service.add_course("CS102", "Other")
        # Drita is not enrolled in CS102 — adding a grade should fail
        with self.assertRaises(ValueError):
            service.add_grade(sid, "CS102", 75)


if __name__ == "__main__":
    unittest.main()
