import pytest
from twttr import shorten

def test_vowel():
    assert shorten("Hello") == "Hll"
    assert shorten("Uhh") == "hh"

def test_number():
    assert shorten("123") == "123"
    assert shorten("hi!") == "h!"
