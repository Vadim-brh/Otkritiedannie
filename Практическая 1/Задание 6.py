import math

class Shape:
    def __init__(self, x=0.0, y=0.0):
        self.x = x
        self.y = y

    def move(self, dx, dy):
        self.x += dx
        self.y += dy
        print(f"Фигура перемещена в точку ({self.x}, {self.y})")

    def area(self):
        raise NotImplementedError("Метод area() должен быть реализован в подклассе")

class Circle(Shape):
    def __init__(self, radius, x=0.0, y=0.0):
        super().__init__(x, y)
        self.radius = radius

    def resize(self, factor):
        self.radius *= factor
        print(f"Радиус круга изменен. Новый радиус: {self.radius}")

    def area(self):
        return math.pi * self.radius ** 2

class Square(Shape):
    def __init__(self, side, x=0.0, y=0.0):
        super().__init__(x, y)
        self.side = side

    def resize(self, factor):
        self.side *= factor
        print(f"Сторона квадрата изменена. Новая сторона: {self.side}")

    def area(self):
        return self.side ** 2

class Rectangle(Shape):
    def __init__(self, width, height, x=0.0, y=0.0):
        super().__init__(x, y)
        self.width = width
        self.height = height

    def resize(self, factor):
        self.width *= factor
        self.height *= factor
        print(f"Размеры прямоугольника изменены. Новые: {self.width} x {self.height}")

    def area(self):
        return self.width * self.height

c = Circle(5, 1, 1)
c.move(2, 3)
c.resize(2)
print(f"Площадь круга: {c.area():.2f}\n")

s = Square(4)
s.move(1, 1)
s.resize(1.5)
print(f"Площадь квадрата: {s.area():.2f}\n")

r = Rectangle(4, 6)
r.resize(1.5)
print(f"Площадь прямоугольника: {r.area():.2f}")