from app.calculator import Calculator

calc = Calculator()

def test_subtract():
    assert calc.subtract(10, 3) == 7

def test_subtract_negative():
    assert calc.subtract(-5, -5) == 0