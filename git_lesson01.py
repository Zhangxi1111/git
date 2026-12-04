from decimal import Decimal
from math import inf


def calculate_loss(mse_loss, physics_loss, physics_weight=0.2):
    if isinstance(physics_weight, Decimal):
        valid_weight = physics_weight.is_finite() and physics_weight >= 0
    else:
        valid_weight = 0 <= physics_weight < inf

    if not valid_weight:
        raise ValueError("physics_weight must be finite and non-negative")

    return mse_loss + physics_weight * physics_loss


print(calculate_loss(2.0, 3.0))
