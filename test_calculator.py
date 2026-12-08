import pytest
from calculator import (
    add_numbers,
    divide_numbers,
    multiply_numbers,
    subtract_numbers,
)

def test_addition():
    assert add_numbers(1, 1) == 2
    assert add_numbers(-2, 5) == 3


def test_subtraction():
    assert subtract_numbers(5, 3) == 2
    assert subtract_numbers(3, 5) == -2


def test_multiplication():
    assert multiply_numbers(3, 4) == 12
    assert multiply_numbers(-2, 3) == -6


def test_division():
    assert divide_numbers(10, 2) == 5
    assert divide_numbers(7, 2) == 3.5
