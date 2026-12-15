import unittest
from selenium import webdriver
from pages.calculator_page import CalculatorPage


class TestSimpleCalculator(unittest.TestCase):

    def setUp(self):
        """Перед каждым тестом — новый браузер и открытая страница."""
        self.driver = webdriver.Chrome()
        self.page = CalculatorPage(self.driver)

    def tearDown(self):
        """После каждого теста — закрыть браузер."""
        self.driver.quit()

    # --- Арифметические операции ---

    def test_addition(self):
        """5 + 3 = 8"""
        result = self.page.calculate(5, 3, "+")
        self.assertEqual(result, "8")

    def test_subtraction(self):
        """10 - 4 = 6"""
        result = self.page.calculate(10, 4, "-")
        self.assertEqual(result, "6")

    def test_multiplication(self):
        """6 * 7 = 42"""
        result = self.page.calculate(6, 7, "*")
        self.assertEqual(result, "42")

    def test_division(self):
        """20 / 4 = 5"""
        result = self.page.calculate(20, 4, "/")
        self.assertEqual(result, "5")

    def test_power(self):
        """2 ** 3 = 8"""
        result = self.page.calculate(2, 3, "**")
        self.assertEqual(result, "8")

 

    def test_zero_plus_zero(self):
        """0 + 0 = 0"""
        result = self.page.calculate(0, 0, "+")
        self.assertEqual(result, "0")

    def test_negative_numbers(self):
        """-5 + 3 = -2"""
        result = self.page.calculate(-5, 3, "+")
        self.assertEqual(result, "-2")

    def test_decimal_numbers(self):
        """1.5 + 2.5 = 4"""
        result = self.page.calculate(1.5, 2.5, "+")
        self.assertEqual(result, "4")



    def test_division_by_zero(self):
        result = self.page.calculate(10, 0, "/")
        self.assertIn(result, ["Infinity", "NaN", "Error", ""])


if __name__ == "__main__":
    unittest.main()