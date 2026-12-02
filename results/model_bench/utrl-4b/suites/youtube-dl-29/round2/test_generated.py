import re
import datetime
import email
from unittest.mock import patch
import pytest
from youtube_dl.utils import unified_strdate


def test_unified_strdate_none():
    assert unified_strdate(None) == None


def test_unified_strdate_20231205():
    result = unified_strdate("2023-12-05")
    expected = "20231205"
    assert result == expected


def test_unified_strdate_20231205_day_first_true():
    # Test with day-first format like dd-mm-yyyy (e.g., 05-12-2023)
    result = unified_strdate("05-12-2023", day_first=True)
    expected = "20231205"
    assert result == expected


def test_unified_strdate_20231205_day_first_false():
    # Test with month first format like mm-dd-yyyy (e.g., 12-05-2023)
    result = unified_strdate("12-05-2023", day_first=False)
    expected = "20231205"
    assert result == expected


def test_unified_strdate_20231205_with_slash():
    result = unified_strdate("2023/12/05")
    expected = "20231205"
    assert result == expected




def test_unified_strdate_20231205_with_time():
    result = unified_strdate("2023-12-05 14:00:00")
    expected = "20231205"
    assert result == expected


def test_unified_strdate_20231205_with_ampm():
    # Input with AM/PM, should be stripped and parsed
    result = unified_strdate("December 5, 2023 12:00 PM")
    expected = "20231205"
    assert result == expected


def test_unified_strdate_invalid_date_no_formats():
    # Test invalid date that doesn't match any format expressions
    result = unified_strdate("invalid_date")
    expected = None
    assert result is None


@patch('youtube_dl.utils.email.utils.parsedate_tz')
def test_email_parsedate_returns_tuple(mock_parsedate):
    mock_parsedate.return_value = (2023, 12, 5, 0, 0, 0, 0, 0, 0)  # Example time tuple
    result = unified_strdate("some_string_that_parsing_should_work_on")
    expected = "20231205"
    assert result == expected


@patch('youtube_dl.utils.email.utils.parsedate_tz')
def test_email_parsedate_returns_none(mock_parsedate):
    mock_parsedate.return_value = None
    result = unified_strdate("test_input")
    expected = None
    assert result is None


def test_unified_strdate_with_timezone_offset():
    # Input with timezone offset like "+00:00" should be stripped and parsed correctly
    input_str = "2023-12-05 +00:00"
    processed = re.sub(r' ?(\+|-)[0-9]{2}:?[0-9]{2}$', '', input_str)
    assert processed == "2023-12-05"
    result = unified_strdate(input_str)
    expected = "20231205"
    assert result == expected


def test_unified_strdate_20230407():
    result = unified_strdate("April 7, 2023")
    expected = "20230407"
    assert result == expected


def test_unified_strdate_20230408():
    result = unified_strdate("Apr 8, 2023")
    expected = "20230408"
    assert result == expected
