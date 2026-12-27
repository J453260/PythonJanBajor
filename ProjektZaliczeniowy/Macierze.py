import operator
from fractions import Fraction

class Matrix(object):
    def __init__(self, rows=1, cols=1):
        self.rows = rows
        self.cols = cols
        self.data = [0] * rows * cols
    def __str__(self):
        return str(self.data)
    def _index(self, pair):
        i, j = pair
        if not (0 <= i < self.rows and 0 <= j < self.cols):
            raise IndexError("indeks poza macierzą")
        return i * self.cols + j
    def __getitem__(self, pair):   # odczyt m[i, j]
        return self.data[self._index(pair)]
    def __setitem__(self, pair, value):   # m[i, j] = value
        self.data[self._index(pair)] = value

    def _combine(self, other, op):
        if not isinstance(other, Matrix):
            return NotImplemented
        if (self.rows, self.cols) != (other.rows, other.cols):
            raise ValueError("macierze muszą mieć te same wymiary")
        result = Matrix(self.rows, self.cols)
        result.data = [op(a, b) for a, b in zip(self.data, other.data)]
        return result

    def __add__(self, other):
        return self._combine(other, operator.add)

    def __sub__(self, other):
        return self._combine(other, operator.sub)

    def __mul__(self, other):
        if not isinstance(other, Matrix):
            return NotImplemented
        if self.cols != other.rows:
            raise ValueError("niezgodne wymiary macierzy")
        result = Matrix(self.rows, other.cols)
        for i in range(self.rows):
            for j in range(other.cols):
                result[i, j] = sum(self[i, k] * other[k, j]
                                   for k in range(self.cols))
        return result

    def _require_square(self):
        if self.rows != self.cols:
            raise ValueError("macierz musi być kwadratowa")

    def transpose(self):
        result = Matrix(self.cols, self.rows)
        for i in range(self.rows):
            for j in range(self.cols):
                result[j, i] = self[i, j]
        return result

    def trace(self):
        self._require_square()
        return sum(self[i, i] for i in range(self.rows))

    def det(self):
        self._require_square()
        n = self.rows
        # kopia jako lista wierszy, na ułamkach (bez błędów zaokrągleń)
        a = [[Fraction(self[i, j]) for j in range(n)] for i in range(n)]
        det = Fraction(1)

        for k in range(n):
            # szukamy wiersza z niezerowym elementem w kolumnie k
            pivot = next((i for i in range(k, n) if a[i][k] != 0), None)
            if pivot is None:
                return 0
            if pivot != k:
                a[k], a[pivot] = a[pivot], a[k]
                det = -det          # zamiana wierszy zmienia znak
            det *= a[k][k]
            # zerujemy elementy pod przekątną
            for i in range(k + 1, n):
                factor = a[i][k] / a[k][k]
                for j in range(k, n):
                    a[i][j] -= factor * a[k][j]

        return int(det) if det.denominator == 1 else float(det)

    def reshape(self, rows, cols):
        if rows <= 0 or cols <= 0:
            raise ValueError("wymiary muszą być dodatnie")
        if rows * cols != self.rows * self.cols:
            raise ValueError("liczba elementów musi pozostać taka sama")
        result = Matrix(rows, cols)
        result.data = self.data.copy()
        return result

def make_matrix(rows, cols, values):
    """Pomocnicza funkcja do testów: macierz z listy wartości."""
    assert len(values) == rows * cols
    m = Matrix(rows, cols)
    m.data = list(values)
    return m


def assert_raises(error, func):
    try:
        func()
    except error:
        return
    raise AssertionError(f"oczekiwano wyjątku {error.__name__}")


def main():
    a = make_matrix(2, 2, [1, 2, 3, 4])
    b = make_matrix(2, 2, [10, 20, 30, 40])
    c = make_matrix(2, 3, [1, 2, 3, 4, 5, 6])

    # odczyt i zapis
    m = Matrix(2, 3)
    m[1, 2] = 7
    assert m[1, 2] == 7
    assert m.data == [0, 0, 0, 0, 0, 7]
    assert_raises(IndexError, lambda: m[0, 3])

    # dodawanie, odejmowanie, mnożenie
    assert (a + b).data == [11, 22, 33, 44]
    assert (b - a).data == [9, 18, 27, 36]
    assert (a * c).data == [9, 12, 15, 19, 26, 33]
    assert a.data == [1, 2, 3, 4]   # argumenty bez zmian
    assert_raises(ValueError, lambda: a + c)
    assert_raises(ValueError, lambda: c * a)

    # transpozycja, ślad, wyznacznik
    t = c.transpose()
    assert (t.rows, t.cols, t.data) == (3, 2, [1, 4, 2, 5, 3, 6])
    assert a.trace() == 5
    assert a.det() == -2
    assert make_matrix(2, 2, [0, 1, 1, 0]).det() == -1   # zamiana wierszy
    assert make_matrix(2, 2, [1, 2, 2, 4]).det() == 0    # osobliwa
    assert make_matrix(3, 3, [2, 0, 1, 1, 3, 2, 1, 1, 4]).det() == 18
    assert_raises(ValueError, c.trace)
    assert_raises(ValueError, c.det)

    # reshape
    d = make_matrix(3, 4, range(1, 13))
    e = d.reshape(2, 6)
    assert (e.rows, e.cols) == (2, 6)
    assert e[1, 0] == 7
    assert d.reshape(1, 12)[0, 11] == 12
    e[0, 0] = 100
    assert d[0, 0] == 1             # kopia danych
    assert_raises(ValueError, lambda: d.reshape(5, 2))

    print("Wszystkie testy przeszły.")
    print(d.reshape(2, 6))


if __name__ == "__main__":
    main()
