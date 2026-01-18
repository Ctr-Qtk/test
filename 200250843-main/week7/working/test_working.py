import pytest
from working import convert

def test_ValueError():
    with pytest.raises(ValueError):
        convert("09:00 AM - 17:00 PM")
    with pytest.raises(ValueError):
        convert("9:00 AM 5:00 PM")
    with pytest.raises(ValueError):
        convert("9:60 AM to 5:60 PM")
    with pytest.raises(ValueError):
        convert("9 AM - 5 PM")
    with pytest.raises(ValueError):
        convert("9 AM5 PM")
    with pytest.raises(ValueError):
        convert("9 AM 5 PM")
    with pytest.raises(ValueError):
        convert("9:72 to 6:30")

def test_PM():
    assert convert("10 PM to 8 AM") == "22:00 to 08:00"
    assert convert("10:30 PM to 8:25 PM") == "22:30 to 20:25"
    assert convert("10 AM to 8:00 PM") == "10:00 to 20:00"

def test_class():
    assert convert("5 AM to 8 PM") == "05:00 to 20:00"
    assert convert("11:29 AM to 12:00 PM") == "11:29 to 12:00"
