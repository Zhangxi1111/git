import unittest
from decimal import Decimal

from git_lesson01 import calculate_loss


class TestLoss(unittest.TestCase):
    def test_zero_physics_loss(self):
        self.assertAlmostEqual(
            calculate_loss(2.0, 0.0), 2.0
        )

    def test_default_physics_weight(self):
        self.assertAlmostEqual(calculate_loss(2.0, 3.0), 2.6)

    def test_custom_physics_weight(self):
        self.assertAlmostEqual(
            calculate_loss(2.0, 3.0, physics_weight=0.5), 3.5
        )

    def test_zero_physics_weight(self):
        self.assertEqual(calculate_loss(2.0, 3.0, physics_weight=0.0), 2.0)

    def test_large_integer_physics_weight(self):
        physics_weight = 10**400
        self.assertEqual(calculate_loss(0, 1, physics_weight), physics_weight)

    def test_decimal_physics_weight(self):
        self.assertEqual(
            calculate_loss(Decimal("2"), Decimal("3"), Decimal("0.5")),
            Decimal("3.5"),
        )

    def test_invalid_physics_weights(self):
        invalid_weights = (
            -0.1,
            float("nan"),
            float("inf"),
            float("-inf"),
            Decimal("NaN"),
        )
        for physics_weight in invalid_weights:
            with self.subTest(physics_weight=physics_weight):
                with self.assertRaises(ValueError):
                    calculate_loss(2.0, 3.0, physics_weight=physics_weight)


if __name__ == "__main__":
    unittest.main()
