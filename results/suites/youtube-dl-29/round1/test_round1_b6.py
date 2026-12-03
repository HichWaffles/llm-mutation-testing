import pytest
from datetime import datetime
from hypothesis import given, strategies as st
from youtube_dl.utils import unified_strdate

# Test cases for mutant M51
@pytest.mark.parametrize("date_str, expected", [
    ("15.05.2023 14:30", "20230515"),
    ("15.05.23 14:30", None),  # M51 changes the year format
])
def test_unified_strdate_mutant_M51(date_str, expected):
    assert unified_strdate(date_str) == expected

# Test cases for mutant M53
@pytest.mark.parametrize("date_str, expected", [
    ("15.05.2023 14:30", "20230515"),
    ("XX15.05.2023 14:30XX", None),  # M53 changes the date format
])
def test_unified_strdate_mutant_M53(date_str, expected):
    assert unified_strdate(date_str) == expected

# Test cases for mutant M56
@pytest.mark.parametrize("date_str, expected", [
    ("2023-05-15T14:30:00Z", "20230515"),
    ("XX2023-05-15T14:30:00ZXX", None),  # M56 changes the date format
])
def test_unified_strdate_mutant_M56(date_str, expected):
    assert unified_strdate(date_str) == expected

# Test cases for mutant M57

# Test cases for mutant M58

# Test cases for mutant M59
@pytest.mark.parametrize("date_str, expected", [
    ("2023-05-15T14:30:00.000000Z", "20230515"),
    ("XX2023-05-15T14:30:00.000000ZXX", None),  # M59 changes the date format
])
def test_unified_strdate_mutant_M59(date_str, expected):
    assert unified_strdate(date_str) == expected

# Test cases for mutant M60
