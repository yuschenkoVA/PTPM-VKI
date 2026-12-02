import unittest
from src.converter import Converter

class TestConverter(unittest.TestCase):

    def test_positive_above_boundary_returns_1000(self):
        self.assertEqual(Converter.do(100.8), 1000)

    def test_very_large_positive_returns_1000(self):
        self.assertEqual(Converter.do(9999.9), 1000)

    def test_exact_positive_boundary_returns_1000(self):

        self.assertEqual(Converter.do(100.7), 1000)

    def test_positive_middle_returns_integer_part(self):
        self.assertEqual(Converter.do(65.7), 65)

    def test_positive_small_returns_integer_part(self):
        self.assertEqual(Converter.do(0.1), 0)

    def test_positive_near_boundary_returns_integer_part(self):

        self.assertEqual(Converter.do(100.6), 100)

    def test_zero_raises_value_error(self):
        with self.assertRaises(ValueError):
            Converter.do(0.0)

    def test_negative_middle_returns_integer_part_minus_5(self):
        self.assertEqual(Converter.do(-20.5), -25)

    def test_negative_small_returns_integer_part_minus_5(self):
        self.assertEqual(Converter.do(-0.1), -5)

    def test_exact_negative_boundary_returns_integer_part_minus_5(self):
        self.assertEqual(Converter.do(-30.4), -35)

    def test_negative_below_boundary_returns_2000(self):
        self.assertEqual(Converter.do(-30.5), -2000)

    def test_very_large_negative_returns_2000(self):
        self.assertEqual(Converter.do(-9999.9), -2000)

    def test_na_pydisat_50(self):
        self.assertEqual(Converter.do(50), 50)

    def test_na_pydisat_minus_50(self):
        self.assertEqual(Converter.do(-50), -2000)