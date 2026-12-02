import re
from youtube_dl.utils import unified_strdate
import datetime
import email.utils





def test_unified_strdate_april_5_2023():
    assert unified_strdate("April 5, 2023") == "20230405"

def test_unified_strdate_20230405_with_time():
    assert unified_strdate("2023-04-05 12:34:56") == "20230405"

def test_unified_strdate_20230405_with_time_and_offset():
    # Input with time and UTC offset, should be parsed correctly
    date_str = "2023-04-05 12:34:56 +0000"
    # Original code removes UTC offset, so the date is 2023-04-05
    assert unified_strdate(date_str) == "20230405"

def test_unified_strdate_20230405_with_timezone():
    # Input with timezone, like "2023-04-05T12:34:56Z"
    date_str = "2023-04-05T12:34:56Z"
    assert unified_strdate(date_str) == "20230405"


def test_unified_strdate_20230405_with_dash_date():
    # Input like "2023-04-05T12:34:56"
    date_str = "2023-04-05T12:34:56"
    assert unified_strdate(date_str) == "20230405"

def test_unified_strdate_20230405_with_email_date():
    # Input like "Wed, 05 Apr 2023 12:34:56 +0000"
    date_str = "Wed, 05 Apr 2023 12:34:56 +0000"
    # The code uses email.utils.parsedate_tz, which parses this and returns the date
    assert unified_strdate(date_str) == "20230405"

def test_unified_strdate_20230405_with_email_date_no_time():
    # Input like "Wed, 05 Apr 2023 00:00:00 +0000"
    date_str = "Wed, 05 Apr 2023 00:00:00 +0000"
    assert unified_strdate(date_str) == "20230405"

def test_unified_strdate_20230405_with_email_date_no_timezone():
    # Input like "Wed, 05 Apr 2023 00:00:00"
    date_str = "Wed, 05 Apr 2023 00:00:00"
