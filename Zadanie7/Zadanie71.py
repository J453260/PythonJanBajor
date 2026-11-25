from math import gcd
import unittest


class Frac:
    """Klasa reprezentująca ułamki."""

    def __init__(self, x=0, y=1):
        if y == 0:
            raise ValueError("mianownik nie może być zerem")
        if y < 0:                      # znak trzymamy w liczniku
            x, y = -x, -y
        d = gcd(x, y)                  # gcd(0, y) == y, więc 0/y -> 0/1
        self.x = x // d
        self.y = y // d

    @staticmethod
    def _to_frac(other):
        """Zamienia int na Frac, inne typy zwraca bez zmian (None)."""
        if isinstance(other, Frac):
            return other
        if isinstance(other, int):
            return Frac(other)
        return None

    def __str__(self):
        return str(self.x) if self.y == 1 else f"{self.x}/{self.y}"

    def __repr__(self):
        return f"Frac({self.x}, {self.y})"

    # --- porównania ---
    def __eq__(self, other):
        other = self._to_frac(other)
        if other is None:
            return NotImplemented
        return self.x == other.x and self.y == other.y

    def __ne__(self, other):
        result = self.__eq__(other)
        return result if result is NotImplemented else not result

    def __lt__(self, other):
        other = self._to_frac(other)
        if other is None:
            return NotImplemented
        return self.x * other.y < other.x * self.y   # mianowniki > 0

    def __le__(self, other):
        other = self._to_frac(other)
        if other is None:
            return NotImplemented
        return self.x * other.y <= other.x * self.y

    # --- arytmetyka ---
    def __add__(self, other):
        other = self._to_frac(other)
        if other is None:
            return NotImplemented
        return Frac(self.x * other.y + other.x * self.y, self.y * other.y)

    __radd__ = __add__

    def __sub__(self, other):
        other = self._to_frac(other)
        if other is None:
            return NotImplemented
        return Frac(self.x * other.y - other.x * self.y, self.y * other.y)

    def __rsub__(self, other):      # int - frac
        return Frac(self.y * other - self.x, self.y)

    def __mul__(self, other):
        other = self._to_frac(other)
        if other is None:
            return NotImplemented
        return Frac(self.x * other.x, self.y * other.y)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self._to_frac(other)
        if other is None:
            return NotImplemented
        if other.x == 0:
            raise ZeroDivisionError("dzielenie przez zero")
        return Frac(self.x * other.y, self.y * other.x)

    def __rtruediv__(self, other):  # int / frac
        other = self._to_frac(other)
        if other is None:
            return NotImplemented
        if self.x == 0:
            raise ZeroDivisionError("dzielenie przez zero")
        return Frac(other.x * self.y, other.y * self.x)

    # Py2
    __div__ = __truediv__
    __rdiv__ = __rtruediv__

    # --- operatory jednoargumentowe ---
    def __pos__(self):
        return self

    def __neg__(self):
        return Frac(-self.x, self.y)

    def __invert__(self):           # odwrotność: ~frac
        if self.x == 0:
            raise ZeroDivisionError("odwrotność zera")
        return Frac(self.y, self.x)

    def __float__(self):
        return self.x / self.y

    def __hash__(self):
        return hash(float(self))    # hash(Frac(2)) == hash(2) == hash(2.0)


class TestFrac(unittest.TestCase):

    def setUp(self):
        self.half = Frac(1, 2)
        self.third = Frac(1, 3)

    def test_init(self):
        self.assertEqual(Frac(2, 4), Frac(1, 2))
        self.assertEqual(Frac(1, -2), Frac(-1, 2))
        self.assertEqual(Frac(0, 5), Frac(0, 1))
        with self.assertRaises(ValueError):
            Frac(1, 0)

    def test_str_repr(self):
        self.assertEqual(str(self.half), "1/2")
        self.assertEqual(str(Frac(4, 2)), "2")
        self.assertEqual(repr(self.half), "Frac(1, 2)")

    def test_compare(self):
        self.assertTrue(self.third < self.half)
        self.assertTrue(self.half > self.third)
        self.assertTrue(self.half >= Frac(2, 4))
        self.assertTrue(self.third <= self.half)
        self.assertTrue(self.half != self.third)
        self.assertEqual(Frac(2), 2)

    def test_add(self):
        self.assertEqual(self.half + self.third, Frac(5, 6))
        self.assertEqual(self.half + 1, Frac(3, 2))
        self.assertEqual(1 + self.half, Frac(3, 2))

    def test_sub(self):
        self.assertEqual(self.half - self.third, Frac(1, 6))
        self.assertEqual(self.half - 1, Frac(-1, 2))
        self.assertEqual(1 - self.half, Frac(1, 2))

    def test_mul(self):
        self.assertEqual(self.half * self.third, Frac(1, 6))
        self.assertEqual(self.half * 4, Frac(2))
        self.assertEqual(4 * self.half, Frac(2))

    def test_div(self):
        self.assertEqual(self.half / self.third, Frac(3, 2))
        self.assertEqual(self.half / 2, Frac(1, 4))
        self.assertEqual(2 / self.half, Frac(4))
        with self.assertRaises(ZeroDivisionError):
            self.half / Frac(0)

    def test_unary(self):
        self.assertEqual(+self.half, self.half)
        self.assertEqual(-self.half, Frac(-1, 2))
        self.assertEqual(~self.half, Frac(2))
        self.assertEqual(float(self.half), 0.5)

    def test_hash(self):
        self.assertEqual(hash(Frac(2)), hash(2))
        self.assertEqual({Frac(2)}, {Frac(4, 2)})
        self.assertEqual(len({Frac(1, 2), Frac(2, 4), 0.5}), 1)


if __name__ == "__main__":
    unittest.main()