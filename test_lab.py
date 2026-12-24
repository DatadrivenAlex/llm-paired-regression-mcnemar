import unittest
from lab import *


class LabTests(unittest.TestCase):
    def test_all_improve(self):
        r = compare(dict.fromkeys('abcd', False), dict.fromkeys('abcd', True))
        self.assertEqual((r.delta, r.p_value), (1, Fraction(1, 8)))
    def test_balanced(self):
        self.assertEqual(compare({'a': True, 'b': False}, {'a': False, 'b': True}).p_value, 1)
    def test_no_discordance(self):
        self.assertEqual(compare({'a': True}, {'a': True}).p_value, 1)
    def test_bad_inputs(self):
        for a, b in [({}, {}), ({'a': True}, {'b': True}), ({'a': 0}, {'a': True})]:
            with self.assertRaises(ValueError):
                compare(a, b)
