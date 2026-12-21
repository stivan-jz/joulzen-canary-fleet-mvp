import unittest
from fleet import page_codes


class PageCodesTests(unittest.TestCase):
    def test_first_page(self):
        self.assertEqual(page_codes(["alpha 1", "beta 2", "gamma 3"], limit=2),
                         (["ALPHA-1", "BETA-2"], "BETA-2"))

    def test_next_page(self):
        self.assertEqual(page_codes(["alpha 1", "beta 2", "gamma 3"], after="BETA-2"),
                         (["GAMMA-3"], None))
