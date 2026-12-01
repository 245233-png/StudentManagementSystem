import unittest
from services import calculate_grade


class TestGrades(unittest.TestCase):

    def test_grade_a(self):
        self.assertEqual(calculate_grade(90), "A")

    def test_grade_b(self):
        self.assertEqual(calculate_grade(80), "B")

    def test_grade_c(self):
        self.assertEqual(calculate_grade(70), "C")

    def test_grade_d(self):
        self.assertEqual(calculate_grade(60), "D")

    def test_grade_f(self):
        self.assertEqual(calculate_grade(40), "F")

    def test_minimum_mark(self):
        self.assertEqual(calculate_grade(0), "F")

    def test_maximum_mark(self):
        self.assertEqual(calculate_grade(100), "A")

    def test_negative_mark(self):
        with self.assertRaises(ValueError):
            calculate_grade(-1)

    def test_above_100(self):
        with self.assertRaises(ValueError):
            calculate_grade(101)

    def test_invalid_text(self):
        with self.assertRaises(ValueError):
            calculate_grade("abc")


if __name__ == "__main__":
    unittest.main()