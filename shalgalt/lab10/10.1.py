# Бодлого 1. Вектор
class Vektor:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __add__(self, busad):
        return Vektor(self.x + busad.x, self.y + busad.y)

    def __sub__(self, busad):
        return Vektor(self.x - busad.x, self.y - busad.y)

    def __mul__(self, too):
        return Vektor(self.x * too, self.y * too)

    def __eq__(self, busad):
        return self.x == busad.x and self.y == busad.y


a = Vektor(2, 3)
b = Vektor(5, 1)
print(a + b)
print(b - a)
print(a * 3)
print(a + b == Vektor(7, 4))
print(a == b)
