import pytest
from datetime import datetime, timedelta
import calendar
import re
from youtube_dl.utils import parse_iso8601
from hypothesis import given, strategies as st

# Test for normal input with 'T' delimiter
def test_parse_iso8601_normal():
    date_str = "2023-04-30T12:34:56"
    assert parse_iso8601(date_str) == calendar.timegm(datetime(2023, 4, 30, 12, 34, 56).timetuple())

# Test for normal input with 't' delimiter
def test_parse_iso8601_t_delimiter():
    date_str = "2023-04-30t12:34:56"
    assert parse_iso8601(date_str, delimiter='t') == calendar.timegm(datetime(2023, 4, 30, 12, 34, 56).timetuple())

# Test for normal input with timezone
def test_parse_iso8601_timezone():
    date_str = "2023-04-30T12:34:56+01:00"
    assert parse_iso8601(date_str) == calendar.timegm((datetime(2023, 4, 30, 12, 34, 56) - timedelta(hours=1)).timetuple())

# Test for normal input with negative timezone
def test_parse_iso8601_negative_timezone():
    date_str = "2023-04-30T12:34:56-01:00"
    assert parse_iso8601(date_str) == calendar.timegm((datetime(2023, 4, 30, 12, 34, 56) + timedelta(hours=1)).timetuple())

# Test for normal input with milliseconds

# Test for normal input with no milliseconds
def test_parse_iso8601_no_milliseconds():
    date_str = "2023-04-30T12:34:56"
    assert parse_iso8601(date_str) == calendar.timegm(datetime(2023, 4, 30, 12, 34, 56).timetuple())

# Test for normal input with no timezone
def test_parse_iso8601_no_timezone():
    date_str = "2023-04-30T12:34:56"
    assert parse_iso8601(date_str) == calendar.timegm(datetime(2023, 4, 30, 12, 34, 56).timetuple())

# Test for normal input with no milliseconds and no timezone
def test_parse_iso8601_no_milliseconds_no_timezone():
    date_str = "2023-04-30T12:34:56"
    assert parse_iso8601(date_str) == calendar.timegm(datetime(2023, 4, 30, 12, 34, 56).timetuple())

# Test for normal input with no milliseconds and no timezone and 't' delimiter
def test_parse_iso8601_no_milliseconds_no_timezone_t_delimiter():
    date_str = "2023-04-30t12:34:56"
    assert parse_iso8601(date_str, delimiter='t') == calendar.timegm(datetime(2023, 4, 30, 12, 34, 56).timetuple())

# Test for normal input with no milliseconds and no timezone and 't' delimiter and timezone
def test_parse_iso8601_no_milliseconds_no_timezone_t_delimiter_timezone():
    date_str = "2023-04-30t12:34:56+01:00"
    assert parse_iso8601(date_str, delimiter='t') == calendar.timegm((datetime(2023, 4, 30, 12, 34, 56) - timedelta(hours=1)).timetuple())

# Test for normal input with no milliseconds and no timezone and 't' delimiter and negative timezone
def test_parse_iso8601_no_milliseconds_no_timezone_t_delimiter_negative_timezone():
    date_str = "2023-04-30t12:34:56-01:00"
    assert parse_iso8601(date_str, delimiter='t') == calendar.timegm((datetime(2023, 4, 30, 12, 34, 56) + timedelta(hours=1)).timetuple())

# Test for normal input with no milliseconds and no timezone and 't' delimiter and milliseconds

# Test for normal input with no milliseconds and no timezone and 't' delimiter and no milliseconds
def test_parse_iso8601_no_milliseconds_no_timezone_t_delimiter_no_milliseconds():
    date_str = "2023-04-30t12:34:56"
    assert parse_iso8601(date_str, delimiter='t') == calendar.timegm(datetime(2023, 4, 30, 12, 34, 56).timetuple())

# Test for normal input with no milliseconds and no timezone and 't' delimiter and no milliseconds and no timezone
def test_parse_iso8601_no_milliseconds_no_timezone_t_delimiter_no_milliseconds_no_timezone():
    date_str = "2023-04-30t12:34:56"
