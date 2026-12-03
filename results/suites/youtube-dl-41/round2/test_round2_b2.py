import pytest
from datetime import datetime
import re
import email.utils
from youtube_dl.utils import unified_strdate

# Test for normal date string
def test_unified_strdate_normal():
    result = unified_strdate("2023-04-30T12:34:56Z")
    assert result == "20230430"

# Test for date string with different format
def test_unified_strdate_different_format():
    result = unified_strdate("30 April 2023")
    assert result == "20230430"

# Test for date string with different format
def test_unified_strdate_different_format2():
    result = unified_strdate("April 30, 2023")
    assert result == "20230430"

# Test for date string with different format

# Test for date string with different format
def test_unified_strdate_different_format4():
    result = unified_strdate("2023-04-30")
    assert result == "20230430"

# Test for date string with different format
def test_unified_strdate_different_format5():
    result = unified_strdate("2023/04/30 12:34:56")
    assert result == "20230430"

# Test for date string with different format
def test_unified_strdate_different_format6():
    result = unified_strdate("2023-04-30 12:34:56")
    assert result == "20230430"

# Test for date string with different format
def test_unified_strdate_different_format7():
    result = unified_strdate("30.04.2023 12:34")
    assert result == "20230430"

# Test for date string with different format
def test_unified_strdate_different_format8():
    result = unified_strdate("2023-04-30T12:34:56Z")
    assert result == "20230430"

# Test for date string with different format
def test_unified_strdate_different_format9():
    result = unified_strdate("2023-04-30T12:34:56.000Z")
    assert result == "20230430"

# Test for date string with different format

# Test for date string with different format

# Test for date string with different format
def test_unified_strdate_different_format12():
    result = unified_strdate("2023-04-30")
    assert result == "20230430"

# Test for date string with different format
def test_unified_strdate_different_format13():
    result = unified_strdate("2023-04-30T12:34")
    assert result == "20230430"

# Test for date string with different format

# Test for date string with different format
def test_unified_strdate_different_format15():
    result = unified_strdate("2023-04-30T12:34:56Z")
    assert result == "20230430"

# Test for date string with different format
