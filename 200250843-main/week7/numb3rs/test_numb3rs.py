import pytest
from numb3rs import validate

def test_validation():
    assert validate("255.255.255.255") == True
    assert validate("1.1.1.1") == True
    assert validate("255.1.1.1") == True
    assert validate("1.255.1.1") == True
    assert validate("1.1.255.1") == True
    assert validate("1.1.1.255") == True
    assert validate("75.1.1.1") == True
    assert validate("1.75.1.1") == True
    assert validate("1.1.75.1") == True
    assert validate("1.1.1.75") == True
    assert validate("0.0.0.0") == True

def test_invalidate():
    assert validate("2000.1.1.1") == False
    assert validate("1.2000.1.1") == False
    assert validate("1.1.2000.1") == False
    assert validate("1.1.1.2000") == False
    assert validate('127.300.1.2') == False
