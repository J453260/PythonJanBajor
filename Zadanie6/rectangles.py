from points import Point
import unittest

class Rectangle:
    """Klasa reprezentująca prostokąt na płaszczyźnie."""

    def __init__(self, x1, y1, x2, y2):
        self.pt1 = Point(x1, y1)
        self.pt2 = Point(x2, y2)

    def __str__(self):         # "[(x1, y1), (x2, y2)]"
        return f"[{self.pt1}, {self.pt2}]"

    def __repr__(self):        # "Rectangle(x1, y1, x2, y2)"
        return f"Rectangle({self.pt1.x}, {self.pt1.y}, {self.pt2.x}, {self.pt2.y})"

    def __eq__(self, other):   # obsługa rect1 == rect2
        return self.pt1 == other.pt1 and self.pt2 == other.pt2

    def __ne__(self, other):        # obsługa rect1 != rect2
        return not self == other

    def center(self):          # zwraca środek prostokąta (Point)
        return Point((self.pt1.x + self.pt2.x) / 2, (self.pt1.y + self.pt2.y) / 2)

    def area(self):            # pole powierzchni (liczba)
        return abs((self.pt2.x - self.pt1.x) * (self.pt2.y - self.pt1.y))

    def move(self, x, y):      # przesunięcie o (x, y)
        self.pt1.x += x
        self.pt1.y += y
        self.pt2.x += x
        self.pt2.y += y
        return self

# Kod testujący moduł.

class TestRectangle(unittest.TestCase):

    def setUp(self):
        """Inicjalizacja nowych przykładowych prostokątów."""
        # Prostokąt o rogach (-1, -1) i (3, 2) -> szerokość 4, wysokość 3, pole 12
        self.r1 = Rectangle(-1, -1, 3, 2)
        # Prostokąt identyczny jak r1
        self.r2 = Rectangle(-1, -1, 3, 2)
        # Inny prostokąt
        self.r3 = Rectangle(2, 2, 6, 5)

    def test_init_and_strings(self):
        self.assertEqual(self.r1.pt1, Point(-1, -1))
        self.assertEqual(self.r1.pt2, Point(3, 2))
        self.assertEqual(str(self.r1), "[(-1, -1), (3, 2)]")
        self.assertEqual(repr(self.r1), "Rectangle(-1, -1, 3, 2)")

    def test_equality(self):
        self.assertEqual(self.r1, self.r2)
        self.assertNotEqual(self.r1, self.r3)
        self.assertTrue(self.r1 != self.r3)
        self.assertFalse(self.r1 != self.r2)

    def test_center(self):
        # Środek odcinka łączącego (-1,-1) i (3,2): ((-1+3)/2, (-1+2)/2) = (1.0, 0.5)
        c = self.r1.center()
        self.assertEqual(c, Point(1.0, 0.5))

    def test_area(self):
        # Szerokość = 3 - (-1) = 4, Wysokość = 2 - (-1) = 3 -> Pole = 12
        self.assertEqual(self.r1.area(), 12)

        # Test innego prostokąta: od (0,0) do (5,5) -> pole 25
        r_square = Rectangle(0, 0, 5, 5)
        self.assertEqual(r_square.area(), 25)

    def test_move(self):
        # Przesunięcie prostokąta (1, 1) do (3, 3) o wektor (2, -4)
        r = Rectangle(1, 1, 3, 3)
        r.move(2, -4)
        self.assertEqual(r.pt1, Point(3, -3))
        self.assertEqual(r.pt2, Point(5, -1))


if __name__ == '__main__':
    unittest.main()