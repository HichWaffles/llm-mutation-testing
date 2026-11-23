import pytest
from snippet.durations import parse_duration, clamp


def test_clamp():
    assert clamp(5, 3, 10) == 5
    assert clamp(1, 3, 10) == 3
    assert clamp(10, 3, 10) == 10
    with pytest.raises(ValueError):
        clamp(5, 10, 3)
