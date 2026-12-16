import math

class Vector3D:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __add__(self, other):
        return Vector3D(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other):
        return Vector3D(self.x - other.x, self.y - other.y, self.z - other.z)

    def dot_product(self, other):
        return self.x * other.x + self.y * other.y + self.z * other.z

    def length(self):
        return math.sqrt(self.x**2 + self.y**2 + self.z**2)

    def angle_between(self, other):
        cos_theta = self.dot_product(other) / (self.length() * other.length())
        return math.degrees(math.acos(cos_theta))

    def __str__(self):
        return f"({self.x}, {self.y}, {self.z})"

v1 = Vector3D(1, 2, 3)
v2 = Vector3D(4, 5, 6)

print(f"v1 = {v1}, v2 = {v2}")
print(f"Сумма: {v1 + v2}")
print(f"Разность: {v1 - v2}")
print(f"Скалярное произведение: {v1.dot_product(v2)}")
print(f"Длина v1: {v1.length():.2f}")
print(f"Угол между векторами: {v1.angle_between(v2):.2f} градусов")