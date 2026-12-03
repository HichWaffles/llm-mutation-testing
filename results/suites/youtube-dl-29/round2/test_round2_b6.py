import pytest
from datetime import datetime
from hypothesis import given, strategies as st
from youtube_dl.utils import unified_strdate

# Test cases for mutant M51
@pytest.mark.parametrize("date_str, expected", [
    ("2023-04-30T23:59:59Z", "20230430"),
    ("2023-04-30T23:59:59.999Z", "20230430"),
    ("2023-04-30T23:59:59.9990Z", "20230430"),
    ("2023-04-30T23:59:59.99900Z", "20230430"),
    ("2023-04-30T23:59:59.999000Z", "20230430"),
])
def test_unified_strdate_mutant_M51(date_str, expected):
    assert unified_strdate(date_str) == expected

# Test cases for mutant M52
@pytest.mark.parametrize("date_str, expected", [
    ("2023-04-30T23:59:59Z", "20230430"),
    ("2023-04-30T23:59:59.999Z", "20230430"),
    ("2023-04-30T23:59:59.9990Z", "20230430"),
    ("2023-04-30T23:59:59.99900Z", "20230430"),
    ("2023-04-30T23:59:59.999000Z", "20230430"),
])
def test_unified_strdate_mutant_M52(date_str, expected):
    assert unified_strdate(date_str) == expected
