import re
import datetime
import email
from unittest.mock import patch
import pytest
from youtube_dl.utils import unified_strdate

def test_unified_strdate_05122023():
    # Test date string "05.12.2023" with day_first=True
    result = unified_strdate("05.12.2023")
    assert result == "20231205"

def test_unified_strdate_12052023():
    # Test date string "12.05.2023" with day_first=True
    result = unified_strdate("12.05.2023")
    assert result == "20230512"

def test_unified_strdate_051223():
    # Test date string "05.12.23" with day_first=True
    result = unified_strdate("05.12.23")
    assert result is None  # Correct behavior if parsing fails

def test_unified_strdate_120523():
    # Test date string "12.05.23" with day_first=True
    result = unified_strdate("12.05.23")
    assert result is None  # Correct behavior if parsing fails

def test_unified_strdate_05122023_day_first_false():
    # Test date string "05.12.2023" with day_first=False
    result = unified_strdate("05.12.2023", day_first=False)
    assert result == "20230512"

def test_unified_strdate_12052023_day_first_false():
    # Test date string "12.05.2023" with day_first=False
    result = unified_strdate("12.05.2023", day_first=False)
    assert result == "20231205"

def test_unified_strdate_05122023_with_slash():
    # Test date string "05/12/2023" with day_first=True
    result = unified_strdate("05/12/2023")
    assert result == "20231205"

def test_unified_strdate_12052023_with_slash():
    # Test date string "12/05/2023" with day_first=True
    result = unified_strdate("12/05/2023")
    assert result == "20230512"

def test_unified_strdate_05122023_with_dash():
    # Test date string "05-12-2023" with day_first=True
    result = unified_strdate("05-12-2023")
    assert result == "20231205"

def test_unified_strdate_12052023_with_dash():
    # Test date string "12-05-2023" with day_first=True
    result = unified_strdate("12-05-2023")
    assert result == "20230512"
