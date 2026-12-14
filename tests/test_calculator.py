import pytest
from comment_auditor import Calculator

def test_calculator_add_and_create():
    calc = Calculator()
    res = calc.add(5, 3)
    assert res == 8
    history = calc.read_history()
    assert len(history) == 1
    assert history[0]["op"] == "add"
    assert history[0]["result"] == 8

def test_calculator_subtract():
    calc = Calculator()
    res = calc.subtract(10, 4)
    assert res == 6

def test_calculator_multiply():
    calc = Calculator()
    res = calc.multiply(3, 7)
    assert res == 21

def test_calculator_divide():
    calc = Calculator()
    res = calc.divide(20, 5)
    assert res == 4.0

def test_calculator_divide_by_zero():
    calc = Calculator()
    with pytest.raises(ValueError, match="Division by zero"):
        calc.divide(10, 0)

def test_calculator_update():
    calc = Calculator()
    calc.add(2, 2)
    history = calc.read_history()
    rec_id = history[0]["id"]
    
    success = calc.update_calculation(rec_id, 10.0)
    assert success is True
    assert calc.read_history()[0]["result"] == 10.0

    # Test updating non-existent ID
    assert calc.update_calculation(999, 1.0) is False

def test_calculator_delete():
    calc = Calculator()
    calc.add(1, 1)
    calc.add(2, 2)
    history = calc.read_history()
    rec_id = history[0]["id"]

    success = calc.delete_calculation(rec_id)
    assert success is True
    assert len(calc.read_history()) == 1

    # Test deleting non-existent ID
    assert calc.delete_calculation(999) is False
