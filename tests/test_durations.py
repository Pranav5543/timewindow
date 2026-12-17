import pytest

from timewindow import parse_duration


def test_single_units():
    assert parse_duration("45s") == 45
    assert parse_duration("2h") == 7200
    assert parse_duration(" 3D ") == 3 * 86400


def test_invalid():
    with pytest.raises(ValueError):
        parse_duration("soon")
