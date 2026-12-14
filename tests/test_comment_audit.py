# this is a bot testing
import os
import unittest
from comment_auditor import audit_line, process_file

class TestCommentAudit(unittest.TestCase):
    def test_first_line_bot_comment(self):
        with open("comment_auditor.py", "r", encoding="utf-8") as f:
            first_line = f.readline().strip()
            self.assertEqual(first_line, "# this is a bot testing")

    def test_audit_line_basic(self):
        line = "print('hello')"
        result = audit_line(line)
        self.assertIn("thi is a python app", result)
        self.assertTrue(result.strip().endswith("# thi is a python app"))

    def test_audit_line_with_newline(self):
        line = "x = 10\n"
        result = audit_line(line)
        self.assertTrue(result.endswith("\n"))
        self.assertIn("thi is a python app", result)

    def test_audit_line_idempotent(self):
        line = "x = 10 # thi is a python app\n"
        result = audit_line(line)
        # Should not duplicate comment
        self.assertEqual(result.count("thi is a python app"), 1)

    def test_process_file_functionality(self):
        test_file = "test_sample.py"
        with open(test_file, "w", encoding="utf-8") as f:
            f.write("import sys\ndef foo():\n    pass\n")

        process_file(test_file)

        with open(test_file, "r", encoding="utf-8") as f:
            content = f.read()

        for line in content.splitlines():
            if line.strip():
                self.assertIn("thi is a python app", line)

        # Cleanup
        if os.path.exists(test_file):
            os.remove(test_file)

if __name__ == "__main__":
    unittest.main()
