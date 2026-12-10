import os
import unittest

class TestCommentAudit(unittest.TestCase):
    def test_readme_contains_bot_comment(self):
        readme_path = "README.md"
        self.assertTrue(os.path.exists(readme_path), "README.md must exist")
        with open(readme_path, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("this is a bot update", content.lower(), "README must contain 'this is a bot update' comment")

if __name__ == "__main__":
    unittest.main()
