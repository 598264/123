# Python Learn

一个简单的Python学习示例项目，用于学习GitHub开源协作。

## 功能

- 简单的计算器工具
- 基础数学运算
- 单元测试示例

## 安装

```bash
git clone https://github.com/598264/python-learn.git
cd python-learn
python calculator.py
```

## 使用

```python
from calculator import Calculator

calc = Calculator()
print(calc.add(2, 3))      # 输出: 5
print(calc.subtract(10, 4)) # 输出: 6
print(calc.multiply(3, 7))  # 输出: 21
print(calc.divide(15, 3))   # 输出: 5.0
```

## 测试

```bash
python -m pytest test_calculator.py
```

## 贡献

欢迎贡献！请查看 [CONTRIBUTING.md](CONTRIBUTING.md) 了解如何参与。

## 许可证

MIT License - 查看 [LICENSE](LICENSE) 了解详情。