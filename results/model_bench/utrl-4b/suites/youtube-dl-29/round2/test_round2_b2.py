import re
import datetime
import email
from unittest.mock import patch
import pytest
from youtube_dl.utils import unified_strdate




def test_unified_strdate_m14():
    # Original format: %Y %m %d
    # Test input "2023 12 05" should be parsed by original code
    date_str = "2023 12 05"
    expected = "20231205"
    result = unified_strdate(date_str)
    assert result == expected

def test_unified_strdate_m15():
    # Original format: %Y %m %d
    # Test input "2023 12 05" should be parsed by original code, but mutant may not
    date_str = "2023 12 05"
    expected = "20231205"
    result = unified_strdate(date_str)
    assert result == expected

def test_unified_strdate_m16():
    # Original format: %Y %m %d
    # Test input "2023 12 05" should not match mutant's format
    date_str = "2023 12 05"
    expected = "20231205"
    result = unified_strdate(date_str)
    assert result == expected

def test_unified_strdate_m17():
    # Original format: %Y/%m/%d %H:%M:%S
    # Test input "2023/12/05 12:00:00" should be parsed by original code
    date_str = "2023/12/05 12:00:00"
    expected = "20231205"
    result = unified_strdate(date_str)
    assert result == expected

def test_unified_strdate_m18():
    # Original format: %Y/%m/%d %H:%M:%S
    # Test input "2023/12/05 12:00:00" should not match mutant's format
    date_str = "2023/12/05 12:00:00"
    expected = "20231205"
    result = unified_strdate(date_str)
    assert result == expected

def test_unified_strdate_m19():
    # Original format: %Y/%m/%d %H:%M:%S
    # Test input "2023/12/05 12:00:00" should not match mutant's format
    date_str = "2023/12/05 12:00:00"
    expected = "20231205"
    result = unified_strdate(date_str)
    assert result == expected
