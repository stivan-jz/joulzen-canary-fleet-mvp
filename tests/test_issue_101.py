import unittest
from fleet import normalize_code


class NormalizeCodeTests(unittest.TestCase):
    def test_repeated_spaces(self):
        self.assertEqual(normalize_code("  van  17  "), "VAN-17")

    def test_ordinary_code(self):
        self.assertEqual(normalize_code("truck 5"), "TRUCK-5")
