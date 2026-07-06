from app.calculator import Calculator

calc = Calculator()

def test_add_positive():
    assert calc.add(5, 4) == 9

def test_add_negative():
    assert calc.add(-2, -5) == -7

def test_add_zero():
    assert calc.add(5, 0) == 5