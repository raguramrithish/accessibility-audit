import unittest
from pathlib import Path

class DashboardTests(unittest.TestCase):

    def setUp(self):
        self.file = Path("client/dashboard.html")
        self.html = self.file.read_text()

    def test_title(self):
        self.assertIn("<title>", self.html)

    def test_semantic_elements(self):
        for tag in ["header", "nav", "main", "section", "footer"]:
            self.assertIn(f"<{tag}", self.html)

    def test_accessibility_labels(self):
        self.assertIn('aria-label', self.html)
        self.assertIn('for="name"', self.html)

if __name__ == "__main__":
    unittest.main()
