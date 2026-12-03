# Experiment 14: Statement coverage and branch coverage
import unittest  # pragma: no cover


def calculate_fee(is_student, has_coupon):
    fee = 100
    if is_student:
        fee -= 20
    if has_coupon:
        fee -= 10
    return fee


# Exclude only the test machinery from the coverage report.
# Every statement and branch in calculate_fee remains measured.
class TestFee(unittest.TestCase):  # pragma: no cover
    def test_both_discounts(self):
        self.assertEqual(calculate_fee(True, True), 70)

    def test_student_only(self):
        self.assertEqual(calculate_fee(True, False), 80)

    def test_coupon_only(self):
        self.assertEqual(calculate_fee(False, True), 90)

    def test_no_discounts(self):
        self.assertEqual(calculate_fee(False, False), 100)


if __name__ == "__main__":  # pragma: no cover
    unittest.main(verbosity=2)
