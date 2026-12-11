import unittest

from duration import minutes_to_seconds


class DurationTests(unittest.TestCase):
    def test_minutes(self):
        self.assertEqual(minutes_to_seconds(2), 120)
