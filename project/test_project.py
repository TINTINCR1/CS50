import pytest
from project.project import add, subtract, multiply, power, divide

def main():
    test_add()
    test_subtract()
    test_multiply()
    test_power()
    test_divide()
    test_zero_division()


def test_add():
    assert add(2 , 2) == 4
def test_subtract():
    assert subtract(2 , 2) == 0
def test_multiply():
    assert multiply(2 , 2) == 4
def test_power():
    assert power(2 , 3) == 8
def test_divide():
    assert divide(4 , 2) == 2
def test_zero_division():
    with pytest.raises(ZeroDivisionError):
        divide(2 , 0)

if __name__ == "__main__":
    main()