import re
import datetime
import email
from unittest.mock import patch
import pytest
from youtube_dl.utils import unified_strdate

def test_m41_format_mismatch():
    # Test with a date string that should be parsed by the original format but not by the mutant
    date_str = "12/05/2023 12:00:00"
    expected = "20230512"  # Correct parsing with day_first=True would be 12th May
    result = unified_strdate(date_str)
    assert result == expected

def test_m42_timetuple_slice():
    # Test with a date string that includes timezone, original code uses 6 elements
    # Mutant uses 7 elements, which is wrong
    date_str = "Wed, 05 Dec 2023 12:00:00 +0000"
    expected = "20231205"
    result = unified_strdate(date_str)
    assert result == expected

def test_m43_timetuple_slice():
    # Same as m42 but with different slice
    date_str = "Wed, 05 Dec 2023 12:00:00 +0000"
    expected = "20231205"
    result = unified_strdate(date_str)
    assert result == expected

def test_m44_timetuple_slice():
    # Test with a date string that includes time, original code uses 6 elements
    # Mutant uses 5 elements, missing hour, minute, second
    date_str = "Wed, 05 Dec 2023 12:00:00"
    expected = "20231205"
    result = unified_strdate(date_str)
    assert result == expected

def test_m41_with_time():
    # Test with a date string that has time and is parsed by original format
    date_str = "12/05/2023 12:00:00"
    expected = "20230512"
    result = unified_strdate(date_str)
    assert result == expected

def test_m42_with_timezone():
    # Test with a date string that has timezone, original code uses 6 elements
    date_str = "Wed, 05 Dec 2023 12:00:00 +0000"
    expected = "20231205"
    result = unified_strdate(date_str)
    assert result == expected

def test_m44_with_time():
    # Test with a date string that has time, original code uses 6 elements
    date_str = "Wed, 05 Dec 2023 12:00:00"
    expected = "20231205"
    result = unified_strdate(date_str)
    assert result == expected


def test_m42_with_no_timezone():
    # Test with a date string without timezone, original code uses 6 elements
    date_str = "Wed, 05 Dec 2023 12:00:00"
    expected = "20231205"
    result = unified_strdate(date_str)
    assert result == expected

