import unittest
import calculator



class TestCalculator(unittest.TestCase):

    def test_add(self):
        result = calculator.add(5,3)
        self.assertEqual(result, 8)

    def test_negative(self):
        result = calculator.add(-5,3)
        self.assertEqual(result, -2)

    def test_divide(self):
        result = calculator.divide(6,3)
        self.assertEqual(result, 2)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculator.divide(5,0)

    def test_check_age_under_18(self):
        result = calculator.check_age(17)
        self.assertFalse(result)

    def test_check_age_18(self):
        result = calculator.check_age(18)
        self.assertTrue(result)

    def test_check_age_65(self):
        result = calculator.check_age(65)
        self.assertTrue(result)

    def test_check_age_66(self):
        result = calculator.check_age(66)
        self.assertFalse(result)

if __name__ == '__main__':
    unittest.main()