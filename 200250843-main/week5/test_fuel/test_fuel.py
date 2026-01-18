import pytest
from fuel import gauge,convert

def test_valueError():
    with pytest.raises(ValueError):
        convert("sd")
        convert("s/d")
        convert("s/50")
    with pytest.raises(ValueError):
        convert("-5/10")
        convert("5/-3")
    with pytest.raises(ValueError):
        convert("1.5/3")
        convert("5/3")

def test_fulltank():
    assert gauge(99) == "F"
    assert gauge(1) == "E"
    assert gauge(0) == "E"

def test_conversion():
    assert convert("3/4") == 75
    assert convert("1/2") == 50
    assert convert("99/100") == 99

def test_zerodivision():
    with pytest.raises(ZeroDivisionError):
        convert(1/0)
    with pytest.raises(ZeroDivisionError):
        convert("1/0")
        convert("cat/0")

def test_percentage():
    assert gauge(30) == "30%"
