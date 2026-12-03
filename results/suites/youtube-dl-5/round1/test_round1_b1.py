import pytest
from datetime import datetime, timedelta
import re
import calendar
import email.utils
from youtube_dl.utils import unified_timestamp, extract_timezone, date_formats

def test_unified_timestamp_none():
    assert unified_timestamp(None) is None

def test_unified_timestamp_empty_string():
    assert unified_timestamp('') is None

def test_unified_timestamp_invalid_format():
    assert unified_timestamp('invalid') is None














