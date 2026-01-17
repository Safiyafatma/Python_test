from typing import List, Tuple, Optional
import numpy as np
import sympy

class Calculator20:
    """Simplified calculator reduced to 20 essential functions."""

    # 1
    def add(self, a: float, b: float) -> float:
        return a + b

    # 2
    def subtract(self, a: float, b: float) -> float:
        return a - b

    # 3
    def multiply(self, a: float, b: float) -> float:
        return a * b

    # 4
    def divide(self, a: float, b: float) -> float:
        if b == 0:
            raise ValueError("Division by zero")
        return a / b

    # 5
    def power(self, a: float, b: float) -> float:
        return a ** b

    # 6
    def sqrt(self, a: float) -> float:
        if a < 0:
            raise ValueError("Negative input")
        return np.sqrt(a)

    # 7
    def factorial(self, n: int) -> int:
        if n < 0:
            raise ValueError("Negative input")
        return int(sympy.factorial(n))

    # 8
    def mean(self, values: List[float]) -> float:
        return float(np.mean(values))

    # 9
    def median(self, values: List[float]) -> float:
        return float(np.median(values))

    # 10
    def standard_deviation(self, values: List[float]) -> float:
        return float(np.std(values))

    # 11
    def is_prime(self, n: int) -> bool:
        return sympy.isprime(n)

    # 12
    def fibonacci(self, n: int) -> int:
        if n <= 1:
            return n
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b

    # 13
    def gcd(self, a: int, b: int) -> int:
        return int(np.gcd(a, b))

    # 14
    def lcm(self, a: int, b: int) -> int:
        return int(np.lcm(a, b))

    # 15
    def quadratic_roots(self, a: float, b: float, c: float) -> Tuple[Optional[float], Optional[float]]:
        if a == 0:
            raise ValueError("a cannot be zero")
        roots = np.roots([a, b, c])
        if np.iscomplexobj(roots):
            return None, None
        return float(roots[0]), float(roots[1])

    # 16
    def temperature_convert(self, celsius: float) -> float:
        return celsius * 9 / 5 + 32

    # 17
    def bmi(self, weight: float, height: float) -> float:
        if height <= 0:
            raise ValueError("Invalid height")
        return weight / (height ** 2)

    # 18
    def sort_list(self, values: List[float]) -> List[float]:
        return sorted(values)

    # 19
    def euclidean_distance(self, p1: Tuple[float, float], p2: Tuple[float, float]) -> float:
        return float(np.linalg.norm(np.array(p1) - np.array(p2)))

    # 20
    def sum_of_digits(self, n: int) -> int:
        return sum(int(d) for d in str(abs(n)))


# Example
if __name__ == "__main__":
    calc = Calculator20()
    print(calc.add(2, 3))
    print(calc.mean([1, 2, 3]))
    print(calc.is_prime(17))