import pytest
from datetime import datetime
from hypothesis import given, strategies as st
from youtube_dl.utils import unified_strdate

# Test normal inputs
def test_unified_strdate_normal():
    assert unified_strdate('2023-04-30') == '20230430'
    assert unified_strdate('30-04-2023') == '20230430'
    assert unified_strdate('2023/04/30') == '20230430'
    assert unified_strdate('2023-04-30 12:34:56') == '20230430'

# Test valid formats with day_first=True
def test_unified_strdate_valid_format_with_day_first():
    assert unified_strdate('30 Apr 2023', day_first=True) == '20230430'
    assert unified_strdate('30.04.2023', day_first=True) == '20230430'
    assert unified_strdate('30/04/2023', day_first=True) == '20230430'

# Test valid formats with month_first=True
def test_unified_strdate_valid_format_with_month_first():
    assert unified_strdate('Apr 30 2023', day_first=False) == '20230430'
    assert unified_strdate('04.30.2023', day_first=False) == '20230430'
    assert unified_strdate('04/30/2023', day_first=False) == '20230430'

# Test round trip

# Test with None input
def test_unified_strdate_none():
    assert unified_strdate(None) is None

# Test with invalid format

# Test with timezone offset
def test_unified_strdate_timezone_offset():
    assert unified_strdate('2023-04-30T12:34:56+00:00') == '20230430'

# Test with AM/PM
def test_unified_strdate_am_pm():
    assert unified_strdate('2023-04-30 12:34:56 PM', day_first=True) == '20230430'
    assert unified_strdate('2023-04-30 12:34:56 pm', day_first=False) == '20230430'

# Test with different separators
