from fractions import Fraction
import unittest

from git_lesson01 import calculate_loss


class TestLoss(unittest.TestCase):
    def test_zero_physics_loss(self):
        self.assertAlmostEqual(
            calculate_loss(2.0, 0.0), 2.0
        )

    def test_default_physics_weight(self):
        self.assertAlmostEqual(
            calculate_loss(2.0, 3.0), 2.6
        )

    def test_custom_physics_weight(self):
        self.assertAlmostEqual(
            calculate_loss(2.0, 3.0, 0.5), 3.5
        )
        self.assertAlmostEqual(
            calculate_loss(2.0, 3.0, physics_weight=1), 5.0
        )
        self.assertAlmostEqual(
            calculate_loss(2.0, 3.0, physics_weight=Fraction(1, 2)), 3.5
        )

    def test_zero_physics_weight(self):
        self.assertAlmostEqual(
            calculate_loss(2.0, 3.0, 0), 2.0
        )
        self.assertAlmostEqual(
            calculate_loss(2.0, 3.0, physics_weight=0.0), 2.0
        )

    def test_negative_physics_weight_raises_value_error(self):
        for invalid_weight in (-0.1, -1, Fraction(-1, 2)):
            with self.subTest(physics_weight=invalid_weight):
                with self.assertRaises(ValueError):
                    calculate_loss(2.0, 3.0, physics_weight=invalid_weight)

    def test_non_finite_physics_weight_raises_value_error(self):
        for invalid_weight in (float("nan"), float("inf"), float("-inf")):
            with self.subTest(physics_weight=invalid_weight):
                with self.assertRaises(ValueError):
                    calculate_loss(2.0, 3.0, physics_weight=invalid_weight)

    def test_invalid_type_physics_weight_raises_type_error(self):
        for invalid_weight in (True, False, None, "0.2", 1 + 2j):
            with self.subTest(physics_weight=invalid_weight):
                with self.assertRaises(TypeError):
                    calculate_loss(2.0, 3.0, physics_weight=invalid_weight)


if __name__ == "__main__":
    unittest.main()
