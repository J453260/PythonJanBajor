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
        """Metoda inicjalizująca przykładowe prostokąty do testów."""
        # Prostokąt o rogach (0, 0) i (4, 3) -> szerokość 4, wysokość 3, pole 12
        self.r1 = Rectangle(0, 0, 4, 3)
        # Prostokąt identyczny jak r1
        self.r2 = Rectangle(0, 0, 4, 3)
        # Inny prostokąt
        self.r3 = Rectangle(1, 1, 5, 5)

    def test_init_and_strings(self):
        """Testowanie konstruktora oraz reprezentacji tekstowych."""
        self.assertEqual(self.r1.pt1, Point(0, 0))
        self.assertEqual(self.r1.pt2, Point(4, 3))
        self.assertEqual(str(self.r1), "[(0, 0), (4, 3)]")
        self.assertEqual(repr(self.r1), "Rectangle(0, 0, 4, 3)")

    def test_equality(self):
        """Testowanie operatorów porównania (__eq__, __ne__)."""
        self.assertEqual(self.r1, self.r2)
        self.assertNotEqual(self.r1, self.r3)
        self.assertTrue(self.r1 != self.r3)
        self.assertFalse(self.r1 != self.r2)

    def test_center(self):
        """Testowanie wyznaczania środka prostokąta."""
        c = self.r1.center()
        self.assertEqual(c, Point(2.0, 1.5))

    def test_area(self):
        """Testowanie obliczania pola powierzchni."""
        # Szerokość = 4, Wysokość = 3 -> Pole = 12
        self.assertEqual(self.r1.area(), 12)

        # Test z prostokątem o ujemnych współrzędnych lub odwrotnej kolejności punktów
        r_neg = Rectangle(-1, -1, 2, 3)
        # abs((2 - (-1)) * (3 - (-1))) = abs(3 * 4) = 12
        self.assertEqual(r_neg.area(), 12)

    def test_move(self):
        """Testowanie przesuwania prostokąta o wektor (x, y)."""
        r = Rectangle(0, 0, 2, 2)
        r.move(3, -1)
        self.assertEqual(r.pt1, Point(3, -1))
        self.assertEqual(r.pt2, Point(5, 1))


if __name__ == '__main__':
    unittest.main()