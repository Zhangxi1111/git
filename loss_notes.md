# 损失函数说明

总损失由 MSE 损失项和加权物理损失项组成，计算公式为：

```text
total_loss = mse_loss + physics_weight * physics_loss
```

当物理损失为零或物理损失权重为零时，总损失等于 MSE 损失。

## 参数说明

`calculate_loss(mse_loss, physics_loss, physics_weight=0.2)`

- `mse_loss`：均方误差（MSE）损失项。
- `physics_loss`：物理约束损失项。
- `physics_weight`（可选，默认值为 `0.2`）：物理损失项权重，用于控制物理损失在总损失中的占比。
  - 允许传入有限的非负实数（如 `0`、`0.0`、`0.2`、`1`、`Fraction(1, 2)` 等）。
  - 传入负数、`NaN` 或正负无穷大（`inf` / `-inf`）时，将抛出 `ValueError`。
  - 传入布尔值（`True` / `False`）或其他非实数类型（如 `None`、字符串、复数）时，将抛出 `TypeError`。

## 使用示例

```python
from git_lesson01 import calculate_loss

# 1. 使用默认权重（0.2），兼容原有两参数调用方式
loss_default = calculate_loss(2.0, 3.0)  # 2.6

# 2. 自定义物理损失权重（支持位置参数和关键字参数）
loss_positional = calculate_loss(2.0, 3.0, 0.5)  # 3.5
loss_keyword = calculate_loss(2.0, 3.0, physics_weight=0.5)  # 3.5

# 3. 将物理损失权重设为 0（仅保留 MSE 损失项）
loss_zero_weight = calculate_loss(2.0, 3.0, physics_weight=0.0)  # 2.0
```
