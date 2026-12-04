# 损失函数说明

总损失为 MSE 损失加上加权物理损失。

```text
total_loss = mse_loss + physics_weight * physics_loss
```

## 参数说明

`calculate_loss(mse_loss, physics_loss, physics_weight=0.2)`

- `mse_loss` 为均方误差（MSE）损失项。
- `physics_loss` 为物理约束损失项。
- `physics_weight` 为可选权重，默认值为浮点数 `0.2`，支持位置参数和关键字参数。

权重须为有限且非负的 `numbers.Real`（如 `int`、`float`、`Fraction`，布尔值除外）或 `Decimal`。负数、`NaN` 和正负无穷大的权重会触发 `ValueError`。布尔值、`None`、字符串、复数等类型会触发 `TypeError`。

`Decimal` 通过 `is_finite()` 检查有限性。`numbers.Real` 权重通过 `0 <= physics_weight < inf` 检查范围，超出浮点表示范围的非负整数和 `Fraction` 也可通过验证。

损失项的有效性由调用方保证，参与算术运算的值须在原类型下兼容。零权重仍按原公式计算。在浮点运算中，零权重乘以有限的物理损失得到零，乘以 `NaN` 或正负无穷大得到 `NaN`。

## 使用示例

```python
from decimal import Decimal

from git_lesson01 import calculate_loss

# 使用默认权重
loss_default = calculate_loss(2.0, 3.0)  # 2.6

# 以位置参数或关键字参数指定权重
loss_positional = calculate_loss(2.0, 3.0, 0.5)  # 3.5
loss_keyword = calculate_loss(2.0, 3.0, physics_weight=0.5)  # 3.5

# 有限物理损失配合零权重
loss_zero_weight = calculate_loss(2.0, 3.0, physics_weight=0.0)  # 2.0

loss_decimal = calculate_loss(Decimal("2"), Decimal("3"), Decimal("0.5"))  # Decimal("3.5")
```
