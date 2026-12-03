import unittest


# Calculator operations
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


# Each method starting with test_ is one unit test.
class TestCalculator(unittest.TestCase):
    def test_add_zero(self):
        self.assertEqual(add(0, 5), 5)

    def test_subtract_zero(self):
        self.assertEqual(subtract(0, 5), -5)

    def test_multiply_zero(self):
        self.assertEqual(multiply(9, 0), 0)

    def test_divide_zero_numerator(self):
        self.assertEqual(divide(0, 5), 0.0)

    def test_add_negative(self):
        self.assertEqual(add(-5, -3), -8)

    def test_subtract_negative(self):
        self.assertEqual(subtract(-5, -3), -2)

    def test_multiply_negative(self):
        self.assertEqual(multiply(-5, -3), 15)

    def test_divide_negative(self):
        self.assertEqual(divide(-10, 2), -5.0)

    def test_add_large(self):
        self.assertEqual(add(10**12, 10**12), 2_000_000_000_000)

    def test_subtract_large(self):
        self.assertEqual(subtract(10**12, 1), 999_999_999_999)

    def test_multiply_large(self):
        self.assertEqual(multiply(10**12, 10**12), 10**24)

    def test_divide_large(self):
        self.assertEqual(divide(10**12, 2), 500_000_000_000.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(5, 0)

    def test_zero_divided_by_zero(self):
        with self.assertRaises(ValueError):
            divide(0, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
