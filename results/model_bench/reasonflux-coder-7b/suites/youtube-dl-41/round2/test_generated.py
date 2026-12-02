import re
from datetime import datetime
import email.utils
import pytest
from youtube_dl.utils import unified_strdate




# Handling empty string and None.
def test_unified_strdate_empty_string():
    assert unified_strdate("") is None


def test_unified_strdate_email_date():
    date_str = "Sat, 1 Oct 2023 12:00:00 +0200"
    timetuple = email.utils.parsedate_tz(date_str)[:6]
    upload_date = datetime(*timetuple).strftime('%Y%m%d')
    assert unified_strdate(date_str) == upload_date
