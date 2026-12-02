import re
import datetime
import email
from unittest.mock import patch
import pytest
from youtube_dl.utils import unified_strdate

def test_unified_strdate_20231205_day_first_true():
    # Test with day_first=True and date "20231205"
    # Original code should return None as it can't parse "20231205" with any format
    assert unified_strdate("20231205", day_first=True) is None

def test_unified_strdate_20231205_day_first_false():
    # Test with day_first=False and date "20231205"
    # Original code should return None as it can't parse "20231205" with any format
    assert unified_strdate("20231205", day_first=False) is None

def test_unified_strdate_20231205_with_slash():
    # Test with "2023/12/05"
    # Original code should return "20231205" as it can parse with %Y/%m/%d
    assert unified_strdate("2023/12/05", day_first=True) == "20231205"

def test_unified_strdate_20231205_with_time():
    # Test with "2023-12-05 12:00:00"
    # Original code should return "20231205"
    assert unified_strdate("2023-12-05 12:00:00", day_first=True) == "20231205"


def test_unified_strdate_invalid_date_no_formats():
    # Test with an invalid date string that doesn't match any format
    # Original code should return None or parse via email
    assert unified_strdate("invalid") is None
