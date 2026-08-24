"""
单元测试 - 计算器类
使用pytest进行测试
"""
import pytest
from calculator import Calculator


@pytest.fixture
def calc():
    """创建计算器实例"""
    return Calculator()


class TestAdd:
    """加法测试"""
    
    def test_add_positive(self, calc):
        assert calc.add(2, 3) == 5
    
    def test_add_negative(self, calc):
        assert calc.add(-1, -1) == -2
    
    def test_add_zero(self, calc):
        assert calc.add(5, 0) == 5


class TestSubtract:
    """减法测试"""
    
    def test_subtract_positive(self, calc):
        assert calc.subtract(10, 4) == 6
    
    def test_subtract_negative_result(self, calc):
        assert calc.subtract(3, 7) == -4


class TestMultiply:
    """乘法测试"""
    
    def test_multiply_positive(self, calc):
        assert calc.multiply(3, 7) == 21
    
    def test_multiply_by_zero(self, calc):
        assert calc.multiply(5, 0) == 0
    
    def test_multiply_negative(self, calc):
        assert calc.multiply(-2, 3) == -6


class TestDivide:
    """除法测试"""
    
    def test_divide_positive(self, calc):
        assert calc.divide(15, 3) == 5.0
    
    def test_divide_decimal(self, calc):
        assert calc.divide(10, 4) == 2.5
    
    def test_divide_by_zero(self, calc):
        with pytest.raises(ValueError) as excinfo:
            calc.divide(10, 0)
        assert "除数不能为0" in str(excinfo.value)


class TestPower:
    """幂运算测试"""
    
    def test_power_positive(self, calc):
        assert calc.power(2, 10) == 1024
    
    def test_power_zero(self, calc):
        assert calc.power(5, 0) == 1


class TestModulo:
    """取模运算测试"""
    
    def test_modulo_positive(self, calc):
        assert calc.modulo(17, 5) == 2
    
    def test_modulo_by_zero(self, calc):
        with pytest.raises(ValueError) as excinfo:
            calc.modulo(10, 0)
        assert "除数不能为0" in str(excinfo.value)


class TestReciprocal:
    """取倒数测试"""
    
    def test_reciprocal_positive(self, calc):
        assert calc.reciprocal(2) == 0.5
    
    def test_reciprocal_fraction(self, calc):
        assert calc.reciprocal(0.5) == 2.0
    
    def test_reciprocal_one(self, calc):
        assert calc.reciprocal(1) == 1.0
    
    def test_reciprocal_negative(self, calc):
        assert calc.reciprocal(-4) == -0.25
    
    def test_reciprocal_zero(self, calc):
        with pytest.raises(ValueError) as excinfo:
            calc.reciprocal(0)
        assert "不能取0的倒数" in str(excinfo.value)