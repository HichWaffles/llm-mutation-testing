import pytest
from datetime import datetime
import re
import email.utils
from youtube_dl.utils import unified_strdate


# Test normal date formats
@pytest.mark.parametrize("date_str, expected", [
    ("2023-04-30", "20230430"),
    ("30/04/2023", "20230430"),
    ("2023-04-30 12:34:56", "20230430"),
    ("2023-04-30T12:34:56Z", "20230430"),
    ("2023-04-30T12:34:56.789Z", "20230430"),
    ("2023-04-30T12:34:56.7890Z", "20230430"),
])
def test_unified_strdate_normal(date_str, expected):
    assert unified_strdate(date_str) == expected

# Correct the tests for various separators and month representations


# Test date formats with different timezone representations
@pytest.mark.parametrize("date_str, expected", [
    ("2023-04-30T12:34:56Z", "20230430"),
    ("2023-04-30T12:34:56+00:00", "20230430"),
    ("2023-04-30T12:34:56-00:00", "20230430"),
])
def test_unified_strdate_timezone_formats(date_str, expected):
    assert unified_strdate(date_str) == expected
