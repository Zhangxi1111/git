def calculate_loss(mse_loss, physics_loss):
    return mse_loss + 0.25 * physics_loss


print(calculate_loss(2.0, 3.0))