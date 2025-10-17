from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)

class Triangle(Shape):
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def area(self):
        # Heron's formula
        s = (self.a + self.b + self.c) / 2
        return (s * (s - self.a) * (s - self.b) * (s - self.c)) ** 0.5

    def perimeter(self):
        return self.a + self.b + self.c

class EquilateralTriangle(Triangle):
    def __init__(self, side):
        super().__init__(side, side, side)

class Parallelogram(Shape):
    def __init__(self, base, side, height):
        self.base = base
        self.side = side
        self.height = height

    def area(self):
        return self.base * self.height

    def perimeter(self):
        return 2 * (self.base + self.side)

class Rhombus(Parallelogram):
    def __init__(self, side, height):
        super().__init__(side, side, height)

def print_shape_info(shape, name):
    print(f"{name}:")
    print(f"  Area: {shape.area()}")
    print(f"  Perimeter: {shape.perimeter()}\n")

# Create shape instances
rect = Rectangle(6, 7)
square = Square(8)
triangle = Triangle(4, 1, 6)
equilateral = EquilateralTriangle(7)
parallelogram = Parallelogram(1, 2, 4)
rhombus = Rhombus(9, 3)

# Print their area and perimeter
print_shape_info(rect, "Rectangle")
print_shape_info(square, "Square")
print_shape_info(triangle, "Triangle")
print_shape_info(equilateral, "Equilateral Triangle")
print_shape_info(parallelogram, "Parallelogram")
print_shape_info(rhombus, "Rhombus")