import pytest
from snippet.durations import parse_duration, clamp

# Test parse_duration

def test_parse_duration_normal():
    assert parse_duration('1h30m') == 5400
    assert parse_duration('45s') == 45
    assert parse_duration('2m5s') == 125

def test_parse_duration_edge_cases():
    assert parse_duration('0h0m0s') == 0
    assert parse_duration('1234567890') is None
    assert parse_duration('1h30m45s') == 5445
    assert parse_duration('1h30') is None
    assert parse_duration('30m') == 1800
    assert parse_duration('1h') == 3600
    assert parse_duration('1s') == 1
    assert parse_duration('') is None


def test_parse_duration_mixed_units():
    assert parse_duration('1h30m45s') == 5445

# Test clamp

def test_clamp_normal():
    assert clamp(5, 3, 10) == 5
    assert clamp(1, 1, 1) == 1
    assert clamp(10, 5, 15) == 10

def test_clamp_edge_cases():
    assert clamp(0, 0, 0) == 0
    assert clamp(100, 0, 50) == 50
    assert clamp(-100, -50, 0) == -50

def test_clamp_invalid_low_high():
    with pytest.raises(ValueError):
        clamp(5, 10, 3)
