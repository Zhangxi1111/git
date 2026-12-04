import unittest
from decimal import Decimal
from fractions import Fraction
from math import isnan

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

    def test_zero_physics_weight_propagates_non_finite_physics_loss(self):
        for physics_loss in (float("nan"), float("inf"), float("-inf")):
            with self.subTest(physics_loss=physics_loss):
                self.assertTrue(isnan(calculate_loss(2.0, physics_loss, 0.0)))

    def test_large_real_physics_weights(self):
        large_integer = 10**400
        for physics_weight in (large_integer, Fraction(large_integer, 3)):
            with self.subTest(physics_weight=physics_weight):
                self.assertEqual(calculate_loss(0, 1, physics_weight), physics_weight)

    def test_decimal_physics_weight(self):
        loss = calculate_loss(Decimal("2"), Decimal("3"), Decimal("0.5"))
        self.assertIsInstance(loss, Decimal)
        self.assertEqual(loss, Decimal("3.5"))

    def test_decimal_physics_weight_requires_compatible_losses(self):
        with self.assertRaises(TypeError):
            calculate_loss(Decimal("2"), 3.0, Decimal("0.5"))

    def test_negative_physics_weight_raises_value_error(self):
        for invalid_weight in (-0.1, -1, Fraction(-1, 2), Decimal("-0.1")):
            with self.subTest(physics_weight=invalid_weight):
                with self.assertRaises(ValueError):
                    calculate_loss(2.0, 3.0, physics_weight=invalid_weight)

    def test_non_finite_physics_weight_raises_value_error(self):
        invalid_weights = (
            float("nan"),
            float("inf"),
            float("-inf"),
            Decimal("NaN"),
            Decimal("sNaN"),
            Decimal("Infinity"),
            Decimal("-Infinity"),
        )
        for invalid_weight in invalid_weights:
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
