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
        """Metoda inicjalizująca przykładowe punkty do testów."""
        self.p1 = Point(1, 2)
        self.p2 = Point(4, 6)
        self.p3 = Point(1, 2)
        self.p4 = Point(0, 0)

    def test_init_and_strings(self):
        """Testowanie konstruktora oraz reprezentacji tekstowych."""
        self.assertEqual(self.p1.x, 1)
        self.assertEqual(self.p1.y, 2)
        self.assertEqual(str(self.p1), "(1, 2)")
        self.assertEqual(repr(self.p1), "Point(1, 2)")

    def test_equality(self):
        """Testowanie operatorów porównania (__eq__, __ne__)."""
        self.assertEqual(self.p1, self.p3)
        self.assertNotEqual(self.p1, self.p2)
        self.assertTrue(self.p1 != self.p2)
        self.assertFalse(self.p1 != self.p3)

    def test_add(self):
        """Testowanie dodawania wektorów (__add__)."""
        result = self.p1 + self.p2
        self.assertEqual(result, Point(5, 8))

    def test_sub(self):
        """Testowanie odejmowania wektorów (__sub__)."""
        result = self.p2 - self.p1
        self.assertEqual(result, Point(3, 4))

    def test_mul(self):
        """Testowanie iloczynu skalarnego (__mul__)."""
        # [1, 2] * [4, 6] = 1*4 + 2*6 = 4 + 12 = 16
        result = self.p1 * self.p2
        self.assertEqual(result, 16)

    def test_cross(self):
        """Testowanie iloczynu wektorowego (cross)."""
        # [1, 2] x [4, 6] = 1*6 - 2*4 = 6 - 8 = -2
        result = self.p1.cross(self.p2)
        self.assertEqual(result, -2)

    def test_length(self):
        """Testowanie długości wektora (length)."""
        # Punkt (3, 4) ma długość 5.0
        p_test = Point(3, 4)
        self.assertAlmostEqual(p_test.length(), 5.0)
        self.assertEqual(self.p4.length(), 0.0)

    def test_hash(self):
        """Testowanie haszowania (umożliwiającego m.in. trzymanie punktów w zbiorach)."""
        point_set = {self.p1, self.p2}
        self.assertIn(self.p3, point_set)  #p3 jest równe p1
        self.assertNotIn(Point(9, 9), point_set)


if __name__ == '__main__':
    unittest.main()