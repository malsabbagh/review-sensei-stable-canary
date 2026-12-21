import unittest

from duration import hours_to_seconds, minutes_to_seconds


class DurationTests(unittest.TestCase):
    def test_minutes(self):
        self.assertEqual(minutes_to_seconds(2), 120)

    def test_hours_zero(self):
        self.assertEqual(hours_to_seconds(0), 0)

    def test_hours_two(self):
        self.assertEqual(hours_to_seconds(2), 7200)

    def test_hours_rejects_bool(self):
        for value in (True, False):
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    hours_to_seconds(value)

    def test_hours_rejects_non_integer(self):
        for value in ('2', 1.5):
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    hours_to_seconds(value)

    def test_hours_rejects_negative(self):
        with self.assertRaises(ValueError):
            hours_to_seconds(-1)
