"""
Python Learn - 简单计算器示例
一个用于学习GitHub开源协作的Python项目
"""


class Calculator:
    """简单的计算器类"""
    
    def add(self, a: float, b: float) -> float:
        """加法运算"""
        return a + b
    
    def subtract(self, a: float, b: float) -> float:
        """减法运算"""
        return a - b
    
    def multiply(self, a: float, b: float) -> float:
        """乘法运算"""
        return a * b
    
    def divide(self, a: float, b: float) -> float:
        """除法运算
        
        Raises:
            ValueError: 当除数为0时
        """
        if b == 0:
            raise ValueError("除数不能为0")
        return a / b
    
    def power(self, a: float, b: float) -> float:
        """幂运算"""
        return a ** b
    
    def modulo(self, a: float, b: float) -> float:
        """取模运算
        
        Raises:
            ValueError: 当除数为0时
        """
        if b == 0:
            raise ValueError("除数不能为0")
        return a % b
    
    def reciprocal(self, x: float) -> float:
        """取倒数
        
        Args:
            x: 要取倒数的数值
            
        Returns:
            1/x 的值
            
        Raises:
            ValueError: 当x为0时
        """
        if x == 0:
            raise ValueError("不能取0的倒数")
        return 1 / x


def main():
    """主函数 - 演示计算器功能"""
    calc = Calculator()
    
    print("Python Learn - 计算器示例")
    print("=" * 40)
    
    # 演示各种运算
    print(f"2 + 3 = {calc.add(2, 3)}")
    print(f"10 - 4 = {calc.subtract(10, 4)}")
    print(f"3 × 7 = {calc.multiply(3, 7)}")
    print(f"15 ÷ 3 = {calc.divide(15, 3)}")
    print(f"2^10 = {calc.power(2, 10)}")
    print(f"17 % 5 = {calc.modulo(17, 5)}")
    
    # 演示错误处理
    try:
        calc.divide(10, 0)
    except ValueError as e:
        print(f"\n错误示例: {e}")


if __name__ == "__main__":
    main()