import pytest

from calculator.core import calculate


def test_addition():
    assert calculate("3.5+2", None) == 5.5


def test_subtraction():
    assert calculate("3.5-2", None) == 1.5


def test_multiplication():
    assert calculate("3.5*2", None) == 7.0


def test_division():
    assert calculate("3/2", None) == 1.5


def test_memory():
    assert calculate("/2", 4.0) == 2.0
    assert calculate("+1", 0.0) == 1.0


def test_negative_numbers():
    assert calculate("2+-5", None) == -3.0
    assert calculate("-2*-5", None) == 10.0


def test_invalid_input():
    with pytest.raises(ValueError):
        calculate("1 2+5", None)


def test_operator_without_memory():
    with pytest.raises(ValueError):
        calculate("+5", None)


def test_division_by_zero():
    with pytest.raises(ZeroDivisionError):
        calculate("9/0", None)
