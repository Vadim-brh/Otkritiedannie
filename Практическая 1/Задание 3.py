class ComplexNumber:
    def __init__(self, real, imag):
        self.real = real
        self.imag = imag

    def __add__(self, other):
        return ComplexNumber(self.real + other.real, self.imag + other.imag)

    def __sub__(self, other):
        return ComplexNumber(self.real - other.real, self.imag - other.imag)

    def __mul__(self, other):
        real_part = self.real * other.real - self.imag * other.imag
        imag_part = self.real * other.imag + self.imag * other.real
        return ComplexNumber(real_part, imag_part)

    def __str__(self):
        sign = "+" if self.imag >= 0 else "-"
        return f"{self.real} {sign} {abs(self.imag)}i"

z1 = ComplexNumber(3, 4)
z2 = ComplexNumber(1, -2)

print(f"z1 = {z1}")
print(f"z2 = {z2}")
print(f"Сумма: {z1 + z2}")
print(f"Разность: {z1 - z2}")
print(f"Произведение: {z1 * z2}")