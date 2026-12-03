import pytest
from datetime import datetime
from hypothesis import given, strategies as st
from youtube_dl.utils import unified_strdate

# Test cases for normal inputs

# Test cases for edge cases and boundary values
@pytest.mark.parametrize("date_str, expected", [
    ("31 Dec 99", None),
    ("Dec 31 99", None),
    ("Invalid Date", None),
    ("None", None),
    ("", None),
])
def test_unified_strdate_edge_cases(date_str, expected):
    assert unified_strdate(date_str) == expected

# Hypothesis property tests to cover a wide range of date formats
