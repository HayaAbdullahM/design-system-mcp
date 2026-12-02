import unittest
from design import get_design_tokens, get_components, validate_design

class TestDesign(unittest.TestCase):
    def test_tokens(self): self.assertEqual(get_design_tokens('spacing')['md'], 16)
    def test_components(self): self.assertIn('button', get_components())
    def test_valid(self): self.assertTrue(validate_design('button','primary','primary','md')['valid'])
    def test_invalid(self): self.assertFalse(validate_design('button','unknown','red','xx')['valid'])
