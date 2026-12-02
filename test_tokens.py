import json
import tempfile
import unittest
from pathlib import Path
from design import load_tokens

class TokenTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "tokens.json"
        self.data = {"colors": {"primary": "#123456"}, "spacing": {"md": 16}, "typography": {"body": 14}}

    def load(self):
        self.path.write_text(json.dumps(self.data), encoding="utf-8")
        return load_tokens(self.path)

    def test_valid(self):
        self.assertEqual(self.load(), self.data)

    def test_invalid_color(self):
        self.data["colors"]["primary"] = "purple"
        with self.assertRaises(ValueError): self.load()

    def test_missing_category(self):
        del self.data["spacing"]
        with self.assertRaises(ValueError): self.load()

    def test_invalid_spacing(self):
        self.data["spacing"]["md"] = -1
        with self.assertRaises(ValueError): self.load()

    def test_boolean(self):
        self.data["typography"]["body"] = True
        with self.assertRaises(ValueError): self.load()

    def test_empty_category(self):
        self.data["colors"] = {}
        with self.assertRaises(ValueError): self.load()

    def test_nonfinite(self):
        self.data["spacing"]["md"] = float("inf")
        with self.assertRaises(ValueError): self.load()
