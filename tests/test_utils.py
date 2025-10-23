import pytest
from src.utils import add, subtract, multiply, divide

def test_add_normal():
    assert add(1, 2, 3) == 6

def test_add_empty():
    assert add() == 0

def test_subtract_normal():
    assert subtract(10, 2, 3) == 5

def test_subtract_empty():
    assert subtract() == 0

def test_multiply_normal():
    assert multiply(2, 3, 4) == 24

def test_divide_normal():
    assert divide(8, 2) == 4

def test_divide_by_zero():
    assert divide(5, 0) == "Error: Division by zero"
