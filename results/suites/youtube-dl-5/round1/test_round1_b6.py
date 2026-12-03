import pytest
from datetime import datetime, timedelta
import re
import calendar
import email.utils
from youtube_dl.utils import unified_timestamp, extract_timezone, date_formats
from hypothesis import given, settings
from hypothesis.strategies import datetimes, integers




def test_unified_timestamp_timezone_adjustment():
    assert unified_timestamp("2023-04-30 12:00 PM +0100") == unified_timestamp("2023-04-30 11:00 AM +0000")
    assert unified_timestamp("2023-04-30 12:00 PM -0100") == unified_timestamp("2023-04-30 01:00 PM +0000")


