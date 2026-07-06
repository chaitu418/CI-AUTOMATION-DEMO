from app.calculator import Calculator

calc = Calculator()

def test_multiply():
    assert calc.multiply(4, 5) == 20

def test_multiply_zero():
    assert calc.multiply(100, 0) == 0