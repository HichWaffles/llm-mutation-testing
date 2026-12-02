import re
import datetime
import email
from unittest.mock import patch
import pytest
from youtube_dl.utils import unified_strdate

def test_unified_strdate_12_05_2023():
    result = unified_strdate("12/05/2023")
    assert result == "20230512"

def test_unified_strdate_05_12_2023():
    result = unified_strdate("05/12/2023")
    assert result == "20231205"

def test_unified_strdate_12_05_2023_day_first_true():
    result = unified_strdate("12/05/2023", day_first=True)
    assert result == "20230512"


def test_unified_strdate_12_05_2023_with_slash():
    result = unified_strdate("12/05/2023")
    assert result == "20230512"

def test_unified_strdate_12_05_2023_with_time():
    result = unified_strdate("12/05/2023 12:00:00")
    assert result == "20230512"

def test_unified_strdate_12_05_2023_with_ampm():
    result = unified_strdate("12/05/2023 12:00:00 PM")
    assert result == "20230512"


def test_email_parsedate_returns_none():
    with patch('email.utils.parsedate_tz', return_value=None):
        result = unified_strdate("test")
        assert result is None


