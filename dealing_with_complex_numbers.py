"""
HackerRank - Classes: Dealing with Complex Numbers
Difficulty: Medium
Category: Classes

Problem:
    Given two complex numbers C and D, implement a Complex class supporting
    addition, subtraction, multiplication, division, and modulus operations
    via Python magic methods, formatted to two decimal places.

Time Complexity: O(1) for each arithmetic and modulus operation
Space Complexity: O(1)
"""

import math


class Complex:
    """Represents a complex number (real + imaginary * i) with operator overloading."""

    def __init__(self, real: float, imaginary: float) -> None:
        self.real = real
        self.imaginary = imaginary

    def __add__(self, no: "Complex") -> "Complex":
        return Complex(self.real + no.real, self.imaginary + no.imaginary)

    def __sub__(self, no: "Complex") -> "Complex":
        return Complex(self.real - no.real, self.imaginary - no.imaginary)

    def __mul__(self, no: "Complex") -> "Complex":
        real = self.real * no.real - self.imaginary * no.imaginary
        imag = self.real * no.imaginary + self.imaginary * no.real
        return Complex(real, imag)

    def __truediv__(self, no: "Complex") -> "Complex":
        denom = no.real ** 2 + no.imaginary ** 2
        real = (self.real * no.real + self.imaginary * no.imaginary) / denom
        imag = (self.imaginary * no.real - self.real * no.imaginary) / denom
        return Complex(real, imag)

    def mod(self) -> "Complex":
        return Complex(math.hypot(self.real, self.imaginary), 0)

    def __str__(self) -> str:
        if self.imaginary == 0:
            return f"{self.real:.2f}+0.00i"
        if self.real == 0:
            sign = "+" if self.imaginary >= 0 else "-"
            return f"0.00{sign}{abs(self.imaginary):.2f}i"
        sign = "+" if self.imaginary > 0 else "-"
        return f"{self.real:.2f}{sign}{abs(self.imaginary):.2f}i"


if __name__ == "__main__":
    c = map(float, input().strip().split())
    d = map(float, input().strip().split())
    x = Complex(*c)
    y = Complex(*d)
    print(*map(str, [x + y, x - y, x * y, x / y, x.mod(), y.mod()]), sep="\n")
