import re
from youtube_dl.utils import unified_strdate
import datetime
import email.utils





def test_unified_strdate_20230405_with_timezone():
    assert unified_strdate('2023-04-05T12:00:00Z') == '20230405'

def test_unified_strdate_20230405_with_timezone_seconds():
    assert unified_strdate('2023-04-05T12:00:00.000Z') == '20230405'

def test_unified_strdate_20230405_with_timezone_millis():
    assert unified_strdate('2023-04-05T12:00:00.123Z') == '20230405'



def test_unified_strdate_20230405_with_timezone_no_colon_seconds():
    assert unified_strdate('2023-04-05T12:00:00Z') == '20230405'

def test_unified_strdate_20230405_with_timezone_no_colon_millis():
    assert unified_strdate('2023-04-05T12:00:00.123Z') == '20230405'

def test_unified_strdate_20230405_with_timezone_no_colon_micro():
    assert unified_strdate('2023-04-05T12:00:00.123456Z') == '20230405'

