"""Your tests. Run them with: python3 run.py test"""
import unittest
from datetime import date

from load import belongs, read_day


class MyTests(unittest.TestCase):

    # An example. Copy it, give the copy a new name that starts with test_,
    # and change what goes in. What you expect comes first: True or False.
    def test_a_day_in_the_middle(self):
        self.assertEqual(True, belongs(date(2026, 3, 15), date(2026, 3, 1), date(2026, 3, 31)))
