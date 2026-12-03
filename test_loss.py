import unittest
from git_lesson01 import calculate_loss


class TestLoss(unittest.TestCase):
    def test_zero_physics_loss(self):
        self.assertAlmostEqual(
            calculate_loss(2.0, 0.0), 2.0
        )


if __name__ == "__main__":
    unittest.main()