import pytest
from datetime import datetime, timedelta
import calendar
import re
from youtube_dl.utils import parse_iso8601
from hypothesis import given, strategies as st

def test_parse_iso8601_normal():
    assert parse_iso8601('2023-04-30T12:34:56') == calendar.timegm(datetime(2023, 4, 30, 12, 34, 56).timetuple())

def test_parse_iso8601_with_timezone():
    assert parse_iso8601('2023-04-30T12:34:56+01:00') == calendar.timegm(datetime(2023, 4, 30, 11, 34, 56).timetuple())

def test_parse_iso8601_with_negative_timezone():
    assert parse_iso8601('2023-04-30T12:34:56-01:00') == calendar.timegm(datetime(2023, 4, 30, 13, 34, 56).timetuple())


def test_parse_iso8601_with_no_timezone():
    assert parse_iso8601('2023-04-30T12:34:56Z') == calendar.timegm(datetime(2023, 4, 30, 12, 34, 56).timetuple())


def test_parse_iso8601_with_none():
    assert parse_iso8601(None) is None

@given(st.text())
def test_parse_iso8601_invalid_format(s):
    with pytest.raises(ValueError):
        parse_iso8601(s)

@given(st.text())
def test_parse_iso8601_invalid_timezone(s):
    with pytest.raises(ValueError):
        parse_iso8601(s)

@given(st.text())
def test_parse_iso8601_invalid_space_instead_of_T(s):
    with pytest.raises(ValueError):
        parse_iso8601(s)

@given(st.text())
def test_parse_iso8601_invalid_Z(s):
    with pytest.raises(ValueError):
        parse_iso8601(s)


