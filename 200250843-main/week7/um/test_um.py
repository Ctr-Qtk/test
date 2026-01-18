import pytest
from um import count

def test_mot():
    assert count("Um") == 1
    assert count("Yuumy") == 0
    assert count("Yum") == 0
    assert count("Yum,") == 0
    assert count("Um, i was, um, thinking, um,") == 3
    assert count("Umami!") == 0

