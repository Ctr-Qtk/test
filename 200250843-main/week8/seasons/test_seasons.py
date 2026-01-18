import pytest
from seasons import get_birth
from seasons import get_age
from datetime import date


def test_valid_birth():
    assert get_birth("2000-01-01") == date(2000, 1, 1)
    with pytest.raises(SystemExit):
        get_birth("2000 01 01")


def test_get_age():
    birth = date(2000, 1, 1)
    today = date.today()
    expected_minutes = (today - birth).days * 24 * 60
    assert get_age(birth) == expected_minutes
