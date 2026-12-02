import unittest
from design import get_design_tokens, get_components, validate_design, check_contrast, suggest_spacing

class TestDesign(unittest.TestCase):
    def test_tokens(self): self.assertEqual(get_design_tokens('spacing')['md'], 16)
    def test_components(self): self.assertIn('button', get_components())
    def test_valid(self): self.assertTrue(validate_design('button','primary','primary','md')['valid'])
    def test_invalid(self): self.assertFalse(validate_design('button','unknown','red','xx')['valid'])

    def test_contrast(self): self.assertTrue(check_contrast('text', 'surface')['aaa_normal'])
    def test_same_color(self): self.assertEqual(check_contrast('primary', 'primary')['ratio'], 1.0)
    def test_spacing(self): self.assertEqual(suggest_spacing(15)['token'], 'md')
    def test_negative_spacing(self):
        with self.assertRaises(ValueError): suggest_spacing(-1)
