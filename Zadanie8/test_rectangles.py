import pytest
from points import Point
from rectangles import Rectangle


@pytest.fixture
def rect():
    """Przykładowy prostokąt o wierzchołkach (1, 2) i (5, 6)."""
    return Rectangle(1, 2, 5, 6)


def test_init_and_from_points():
    p1 = Point(1, 2)
    p2 = Point(5, 6)
    r1 = Rectangle(1, 2, 5, 6)
    r2 = Rectangle.from_points((p1, p2))
    assert r1 == r2

    # Błędna liczba punktów lub niepoprawny typ
    with pytest.raises(ValueError):
        Rectangle.from_points((p1,))
    with pytest.raises(TypeError):
        Rectangle.from_points(((1, 2), (5, 6)))


def test_str_and_repr(rect):
    assert str(rect) == "[(1, 2), (5, 6)]"
    assert repr(rect) == "Rectangle(1, 2, 5, 6)"


def test_eq_and_ne(rect):
    assert rect == Rectangle(1, 2, 5, 6)
    assert rect != Rectangle(0, 0, 5, 6)


def test_numeric_properties(rect):
    assert rect.top == 6
    assert rect.bottom == 2
    assert rect.left == 1
    assert rect.right == 5
    assert rect.width == 4
    assert rect.height == 4

    # Test dla odwróconej kolejności punktów (prawy górny -> lewy dolny)
    r_reversed = Rectangle(5, 6, 1, 2)
    assert r_reversed.top == 6
    assert r_reversed.bottom == 2
    assert r_reversed.left == 1
    assert r_reversed.right == 5


def test_point_properties(rect):
    assert rect.topleft == Point(1, 6)
    assert rect.bottomleft == Point(1, 2)
    assert rect.topright == Point(5, 6)
    assert rect.bottomright == Point(5, 2)
    assert rect.center == Point(3, 4)


def test_readonly_properties(rect):
    """Sprawdzenie, czy atrybuty wirtualne są faktycznie tylko do odczytu."""
    readonly_attrs = [
        "top", "bottom", "left", "right", "width", "height",
        "topleft", "bottomleft", "topright", "bottomright", "center"
    ]
    for attr in readonly_attrs:
        with pytest.raises(AttributeError):
            setattr(rect, attr, 10)


def test_area(rect):
    assert rect.area() == 16


def test_move(rect):
    moved = rect.move(2, -1)
    assert moved == Rectangle(3, 1, 7, 5)
    assert rect.center == Point(5, 3)