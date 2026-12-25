from __future__ import annotations

import math


class Complex:
    def __init__(self, real: float, imaginary: float) -> None:
        self.real = real
        self.imaginary = imaginary

    def __add__(self, no: Complex) -> Complex:
        return Complex(self.real + no.real, self.imaginary + no.imaginary)

    def __sub__(self, no: Complex) -> Complex:
        return Complex(self.real - no.real, self.imaginary - no.imaginary)

    def __mul__(self, no: Complex) -> Complex:
        real = self.real * no.real - self.imaginary * no.imaginary
        imag = self.real * no.imaginary + self.imaginary * no.real
        return Complex(real, imag)

    def __truediv__(self, no: Complex) -> Complex:
        denom = no.real**2 + no.imaginary**2
        real = (self.real * no.real + self.imaginary * no.imaginary) / denom
        imag = (self.imaginary * no.real - self.real * no.imaginary) / denom
        return Complex(real, imag)

    def mod(self) -> Complex:
        magnitude = math.sqrt(self.real**2 + self.imaginary**2)
        return Complex(magnitude, 0.0)

    def __str__(self) -> str:
        if self.imaginary == 0:
            result = f"{self.real:.2f}+0.00i"
        elif self.real == 0:
            if self.imaginary >= 0:
                result = f"0.00+{self.imaginary:.2f}i"
            else:
                result = f"0.00-{abs(self.imaginary):.2f}i"
        elif self.imaginary > 0:
            result = f"{self.real:.2f}+{self.imaginary:.2f}i"
        else:
            result = f"{self.real:.2f}-{abs(self.imaginary):.2f}i"
        return result


if __name__ == "__main__":
    c = list(map(float, input().split()))
    d = list(map(float, input().split()))
    x = Complex(*c)
    y = Complex(*d)
    print("\n".join(map(str, [x + y, x - y, x * y, x / y, x.mod(), y.mod()])))