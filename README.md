# Git 与双 AI Agent 科研开发入门实践

本项目把一个固定物理损失权重的 Python 函数改为可配置权重，用这项任务练习科研代码的版本管理、双 Agent 并行开发、交叉审核和测试验收。Codex 与 Antigravity 在同一 Git 仓库的独立工作树内开发，由人工审核整合结果并标记里程碑。

## 实践过程

| 阶段 | 完成的工作 | Git 记录 |
| --- | --- | --- |
| 建立基线 | 从只返回 MSE 的函数起步，再引入物理损失项，初始固定权重为 `0.1`。 | `36620f0`、`dc4d588` |
| 回退练习 | 在 `lesson02-reset` 练习用 `git reset` 移动分支指针，再用 `git revert` 生成撤销物理损失项的提交。 | `cd558ec` |
| 首次并行开发与整合 | Codex 将固定权重调整为 `0.2` 并补充说明。Antigravity 提出 `0.3` 并加入单元测试。整合分支采用 Codex 的权重，通过 `git cherry-pick` 吸收 Antigravity 的测试，再补入 Codex 的说明。 | `agent/codex`、`agent/antigravity`、`aa14235` |
| 冲突练习 | 在 `lesson05-conflict` 的 cherry-pick 练习中处理对同一权重行的修改，将该练习分支的权重定为 `0.25`。 | `236d779` |
| 审核与合并 | 在 `lesson06-review` 补充独立工作树、审核测试和标签的协作约定，经 GitHub PR #1 合入 `main`。 | `2ad2cc8`、`ae114ce` |
| 第七课双 Agent 同题实验 | Codex 和 Antigravity 均从 `ae114ce` 出发，独立完成权重参数化，再交叉审核。整合分支综合两种实现，经测试后快进合入 `main`。 | `e8ba66b`、`ee003a5`、`b0bb223` |

## 第七课的最终方案

使用 `git show` 和 `git diff` 对照双方的提交、测试和用法说明，最终以 Antigravity 的 `ee003a5` 为整合起点。

| 来源 | 纳入最终版本的成果 |
| --- | --- |
| Antigravity `ee003a5` | 默认权重常量、显式类型检查、函数文档字符串和模块入口保护，以及非法类型和普通 `Fraction` 的测试。 |
| Codex `e8ba66b` | 使用 `0 <= physics_weight < inf` 校验实数权重，避免校验超大整数和 `Fraction` 时的浮点转换溢出。用 `Decimal.is_finite()` 检查 Decimal 有限性，并保留超大整数和 Decimal 测试。 |
| 整合 `b0bb223` | 合并重复用例，补测超大 `Fraction`、Decimal 信号 NaN 和正负无穷大、类型算术兼容性，以及零权重下的非有限浮点物理损失。 |

函数 `calculate_loss(mse_loss, physics_loss, physics_weight=0.2)` 计算 `mse_loss + physics_weight * physics_loss`。默认值兼容原有两参数调用，自定义权重可通过位置参数或关键字传入。

权重接受有限且非负的实数和 `Decimal`，布尔值除外。类型不符合要求时抛出 `TypeError`，权重为负数、NaN 或正负无穷大时抛出 `ValueError`。损失项的有效性与原类型算术兼容性由调用方保证。零权重仍参与原公式的乘加，非有限损失遵循参与运算类型的算术规则。

## 查看与验证

- `git_lesson01.py` 包含损失函数和脚本示例。
- `test_loss.py` 包含默认、自定义和零权重，以及异常、超大整数、分数和十进制数的测试。
- `loss_notes.md` 说明计算公式、类型和异常，提供用法示例。

在仓库根目录执行以下命令。本地存档中的主仓库位于 `git/`。

```powershell
python -B -m unittest -v
python -B git_lesson01.py
python -B -c "import git_lesson01"
git diff --check
```

最终版本使用 Python 标准库，11 项单元测试全部通过。直接运行脚本输出 `2.6`，导入模块保持静默，`git diff --check` 通过。

可用以下只读命令复查两份方案和整合提交。

```powershell
git show --stat e8ba66b
git show --stat ee003a5
git diff ee003a5 e8ba66b -- git_lesson01.py test_loss.py loss_notes.md
git show b0bb223 -- git_lesson01.py test_loss.py loss_notes.md
```

## 里程碑标签

| 标签 | 目标提交 | 阶段 |
| --- | --- | --- |
| `v0.1-baseline` | `36620f0` | 初始 MSE 损失函数 |
| `v0.2-physics-loss` | `dc4d588` | 引入固定权重的物理损失 |
| `v0.3-integrated` | `aa14235` | 首次择优整合 |
| `v0.4-dual-agent` | `b0bb223` | 双 Agent 同题开发、交叉审核和最终代码整合 |

## 本地存档结构

2026 年 12 月 4 日采集以下 8 个工作树。目录 `git/.git` 保存共享的 Git 对象、分支和标签，其余工作树通过相对路径关联。移动本地存档时应一并移动外层目录。

| 目录 | 分支 | 采集时的 HEAD |
| --- | --- | --- |
| `git` | `main` | `b0bb223` |
| `git-codex` | `agent/codex` | `9da9234` |
| `git-antigravity` | `agent/antigravity` | `ffc6d9a` |
| `git-integration` | `integration` | `aa14235` |
| `git-review` | `lesson06-review` | `2ad2cc8` |
| `git-l7-codex` | `lesson07/codex` | `e8ba66b` |
| `git-l7-antigravity` | `lesson07/antigravity` | `ee003a5` |
| `git-l7-integration` | `lesson07/integration` | `b0bb223` |

`lesson02-reset` 和 `lesson05-conflict` 以分支形式保存在同一仓库中。本地副本同时保留了各工作树的文件状态，包括本地开发配置和已有的 Python 缓存。
