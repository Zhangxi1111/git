from decimal import Decimal
from math import inf
from numbers import Real

DEFAULT_PHYSICS_WEIGHT = 0.2


def calculate_loss(mse_loss, physics_loss, physics_weight=DEFAULT_PHYSICS_WEIGHT):
    """计算由 MSE 损失项和加权物理损失项组成的总损失。"""
    if isinstance(physics_weight, bool) or not isinstance(
        physics_weight, (Real, Decimal)
    ):
        raise TypeError("physics_weight 必须为 numbers.Real（布尔值除外）或 Decimal。")

    if isinstance(physics_weight, Decimal):
        valid_weight = physics_weight.is_finite() and physics_weight >= 0
    else:
        valid_weight = 0 <= physics_weight < inf

    if not valid_weight:
        raise ValueError("physics_weight 必须是有限的非负实数，不能为负数、NaN 或无穷大。")
    return mse_loss + physics_weight * physics_loss


if __name__ == "__main__":
    print(calculate_loss(2.0, 3.0))
