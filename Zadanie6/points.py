import unittest
import math

class Point:
    """Klasa reprezentująca punkty na płaszczyźnie."""

    def __init__(self, x, y):  # konstruktor
        self.x = x
        self.y = y

    def __str__(self): # zwraca string "(x, y)"
        return f"({self.x}, {self.y})"

    def __repr__(self): # zwraca string "Point(x, y)"
        return f"Point({self.x}, {self.y})"

    def __eq__(self, other): # obsługa point1 == point2
        return self.x == other.x and self.y == other.y

    def __ne__(self, other): # obsługa point1 != point2
        return not self == other

    # Punkty jako wektory 2D.
    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Point(self.x - other.x, self.y - other.y)

    def __mul__(self, other):
        # Iloczyn skalarny, zwraca liczbę
        return self.x * other.x + self.y * other.y

    def cross(self, other):
        # v1 x v2, iloczyn wektorowy 2D, zwraca liczbę
        return self.x * other.y - self.y * other.x

    def length(self):
        # Długość wektora
        return math.hypot(self.x, self.y)

    def __hash__(self):
        return hash((self.x, self.y))



# Kod testujący moduł.

class TestPoint(unittest.TestCase):

    def setUp(self):
        """Inicjalizacja nowych przykładowych punktów."""
        self.p1 = Point(2, 3)
        self.p2 = Point(5, 7)
        self.p3 = Point(2, 3)
        self.p4 = Point(0, 0)

    def test_init_and_strings(self):
        self.assertEqual(self.p1.x, 2)
        self.assertEqual(self.p1.y, 3)
        self.assertEqual(str(self.p1), "(2, 3)")
        self.assertEqual(repr(self.p1), "Point(2, 3)")

    def test_equality(self):
        self.assertEqual(self.p1, self.p3)
        self.assertNotEqual(self.p1, self.p2)
        self.assertTrue(self.p1 != self.p2)
        self.assertFalse(self.p1 != self.p3)

    def test_add(self):
        # (2+5, 3+7) = (7, 10)
        result = self.p1 + self.p2
        self.assertEqual(result, Point(7, 10))

    def test_sub(self):
        # (5-2, 7-3) = (3, 4)
        result = self.p2 - self.p1
        self.assertEqual(result, Point(3, 4))

    def test_mul(self):
        # 2*5 + 3*7 = 10 + 21 = 31
        result = self.p1 * self.p2
        self.assertEqual(result, 31)

    def test_cross(self):
        # 2*7 - 3*5 = 14 - 15 = -1
        result = self.p1.cross(self.p2)
        self.assertEqual(result, -1)

    def test_length(self):
        # Punkt (6, 8) ma długość 10.0 (zamiast 3,4,5)
        p_test = Point(6, 8)
        self.assertAlmostEqual(p_test.length(), 10.0)
        self.assertEqual(self.p4.length(), 0.0)

    def test_hash(self):
        point_set = {self.p1, self.p2}
        self.assertIn(self.p3, point_set)  # p3 jest równe p1
        self.assertNotIn(Point(10, 20), point_set)


if __name__ == '__main__':
    unittest.main()