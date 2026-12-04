# 损失函数说明

总损失为 `mse_loss + physics_weight * physics_loss`。`physics_weight` 是可选参数，默认值为 `0.2`。

权重须为有限的非负实数。负数、`NaN` 和正负无穷大会触发 `ValueError`。物理损失为有限值时，权重或物理损失为零都会使总损失等于 MSE 损失。

```python
calculate_loss(2.0, 3.0)                      # 2.6，使用默认权重
calculate_loss(2.0, 3.0, physics_weight=0.5)  # 3.5
calculate_loss(2.0, 3.0, physics_weight=0.0)  # 2.0
```
