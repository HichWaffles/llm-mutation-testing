import pytest
import re
import datetime
import email
import youtube_dl

def test_unified_strdate_none():
    assert youtube_dl.utils.unified_strdate(None) is None

def test_unified_strdate_valid_yyyy_mm_dd():
    assert youtube_dl.utils.unified_strdate('2023-05-01') == '20230501'

def test_unified_strdate_day_first_true():
    assert youtube_dl.utils.unified_strdate('01-05-2023', day_first=True) == '20230501'

def test_unified_strdate_day_first_false():
    assert youtube_dl.utils.unified_strdate('05-01-2023', day_first=False) == '20230501'

def test_unified_strdate_with_time():
    assert youtube_dl.utils.unified_strdate('2023-05-01T12:34:56Z') == '20230501'

def test_unified_strdate_invalid_date():
    assert youtube_dl.utils.unified_strdate('2023-02-30') is None

def test_unified_strdate_with_commas():
    assert youtube_dl.utils.unified_strdate('2023-05-01, 12:34:56') == '20230501'

def test_unified_strdate_with_am_pm():
    assert youtube_dl.utils.unified_strdate('May 1, 2023 12:34 PM') == '20230501'

def test_unified_strdate_with_email_date():
    assert youtube_dl.utils.unified_strdate('Wed, 1 May 2023 12:34:56 +0000') == '20230501'

def test_unified_strdate_with_timezone():
    assert youtube_dl.utils.unified_strdate('2023-05-01T12:34:56Z') == '20230501'

def test_unified_strdate_with_timezone_fraction():
    assert youtube_dl.utils.unified_strdate('2023-05-01T12:34:56.789Z') == '20230501'

def test_unified_strdate_with_timezone_no_fraction():
    assert youtube_dl.utils.unified_strdate('2023-05-01T12:34:56Z') == '20230501'




