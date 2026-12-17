import math


class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

    def __add__(self, other):
        if isinstance(other, tuple):
            other = Vector(*other)

        if not isinstance(other, Vector):
            return NotImplemented

        return Vector(self.x + other.x, self.y + other.y)

    def __mul__(self, number):
        return Vector(self.x * number, self.y * number)

    def __rmul__(self, number):
        return self * number

    def __eq__(self, other):
        if not isinstance(other, Vector):
            return False

        return self.x == other.x and self.y == other.y

    def __abs__(self):
        return math.sqrt(self.x ** 2 + self.y ** 2)


v = Vector(1, 2)
w = Vector(3, 4)

print(v + w)
print(v * 3)
print(2 * v)
print(abs(w))
print(v + v == v * 2)