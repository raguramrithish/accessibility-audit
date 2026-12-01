import unittest
from pathlib import Path

class DashboardTests(unittest.TestCase):

    def setUp(self):
        self.html = Path("client/index.html").read_text()

    def test_title(self):
        self.assertIn("<title>", self.html)

    def test_semantic_tags(self):
        for tag in ["header", "nav", "aside", "main",
                    "section", "article", "footer"]:
            self.assertIn(f"<{tag}", self.html)

    def test_accessibility(self):
        self.assertIn('aria-label', self.html)
        self.assertIn('aria-modal="true"', self.html)
        self.assertIn('<fieldset>', self.html)
        self.assertIn('<label', self.html)

if __name__ == "__main__":
    unittest.main()
