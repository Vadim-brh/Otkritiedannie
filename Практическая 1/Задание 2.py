import cmath

class QuadraticEquation:
    def __init__(self, a, b, c):
        if a == 0:
            raise ValueError("Коэффициент 'a' не может быть равен нулю.")
        self.a = a
        self.b = b
        self.c = c

    def solve(self):
        discriminant = (self.b ** 2) - (4 * self.a * self.c)
        if discriminant > 0:
            x1 = (-self.b + discriminant**0.5) / (2 * self.a)
            x2 = (-self.b - discriminant**0.5) / (2 * self.a)
            return f"Два действительных корня: x1 = {x1:.2f}, x2 = {x2:.2f}"
        elif discriminant == 0:
            x = -self.b / (2 * self.a)
            return f"Один действительный корень: x = {x:.2f}"
        else:
            x1 = (-self.b + cmath.sqrt(discriminant)) / (2 * self.a)
            x2 = (-self.b - cmath.sqrt(discriminant)) / (2 * self.a)
            return f"Два комплексных корня: x1 = {x1}, x2 = {x2}"

    def __str__(self):
        return f"Уравнение: {self.a}x² + {self.b}x + {self.c} = 0"

eq1 = QuadraticEquation(1, -5, 6)
print(eq1)
print(eq1.solve())

eq2 = QuadraticEquation(1, 2, 5)
print("\n" + str(eq2))
print(eq2.solve())