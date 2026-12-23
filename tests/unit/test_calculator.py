import pytest
from app.calculator import add, subtract, multiply, divide

@pytest.mark.unit
@pytest.mark.parametrize("a,b,expected", [(1, 2, 3), (-1, 5, 4), (0, 0, 0)])
def test_add(a, b, expected):
    assert add(a, b) == expected

@pytest.mark.unit
def test_sub_mul_div():
    assert subtract(5, 2) == 3
    assert multiply(3, 4) == 12
    assert divide(10, 2) == 5

@pytest.mark.unit
def test_divide_zero():
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)
