import pytest
from snippet.durations import parse_duration, clamp

# Test cases for parse_duration
@pytest.mark.parametrize("text, expected", [
    ("1h30m", 5400),
    ("45s", 45),
    ("2m5s", 125),
    ("", None),
    ("1h30m ", 5400),  # Fix: spaces should be ignored
    (" 1h30m", 5400),   # Fix: leading spaces should be ignored
    ("\n1h30m", 5400),  # Fix: trailing newlines should be ignored
])
def test_parse_duration(text, expected):
    assert parse_duration(text) == expected


# Test cases for clamp
@pytest.mark.parametrize("value, low, high, expected", [
    (5, 3, 10, 5),
    (1, 1, 10, 1),
    (10, 1, 10, 10),
    (5, 10, 3, ValueError),
    (5, 5, 5, 5),
    (0, -10, 10, 0),
    (-5, -10, 0, -5),
    (15, 0, 10, 10),
])
def test_clamp(value, low, high, expected):
    if isinstance(expected, type) and issubclass(expected, Exception):
        with pytest.raises(expected):
            clamp(value, low, high)
    else:
        assert clamp(value, low, high) == expected
