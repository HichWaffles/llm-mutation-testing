import pytest
from datetime import datetime, timedelta
import re
import calendar
import email.utils
from youtube_dl.utils import unified_timestamp, extract_timezone, date_formats

# Constants
DATE_FORMATS_DAY_FIRST = [
    '%d %b %Y %H:%M:%S',
    '%d/%m/%Y %H:%M:%S',
    '%Y-%m-%d %H:%M:%S',
    '%d %b %Y %H:%M',
    '%d/%m/%Y %H:%M',
    '%Y-%m-%d %H:%M',
    '%d %b %Y',
    '%d/%m/%Y',
    '%Y-%m-%d',
]
DATE_FORMATS_MONTH_FIRST = [
    '%b %d %Y %H:%M:%S',
    '%m/%d/%Y %H:%M:%S',
    '%Y-%m-%d %H:%M:%S',
    '%b %d %Y %H:%M',
    '%m/%d/%Y %H:%M',
    '%Y-%m-%d %H:%M',
    '%b %d %Y',
    '%m/%d/%Y',
    '%Y-%m-%d',
]

# Test cases
def test_unified_timestamp_none():
    assert unified_timestamp(None) is None

def test_unified_timestamp_empty_string():
    assert unified_timestamp('') is None

def test_unified_timestamp_invalid_format():
    assert unified_timestamp('invalid date') is None





# Hypothesis property tests
from hypothesis import given, strategies as st


