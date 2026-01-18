import pytest
from plates import is_valid

def test_zerofirst():
    assert is_valid("CS05") == False
    assert is_valid("0CS5") == False

def test_length():
    assert is_valid("CS50AABBBB") == False
    assert is_valid("C") == False

def test_punctuation():
    assert is_valid("CS50 !") == False

def test_startwithnumber():
    assert is_valid("50CS") == False
    assert is_valid("12345") == False
    assert is_valid("CS50CS") == False

