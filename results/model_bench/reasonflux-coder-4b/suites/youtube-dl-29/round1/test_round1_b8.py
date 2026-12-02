import pytest
import re
import datetime
import email
import youtube_dl






def test_mutant_m78():
    # Check that timetuple[:7] works correctly when passed into datetime.datetime()
    upload_date = datetime.datetime(*email.utils.parsedate_tz('Mon, 31 May 2024 12:34:56 +0000')[:7]).strftime('%Y%m%d')
    assert upload_date == '20240531'


def test_mutant_m79():
    # Timetuple slicing up to :5 (without hour or minute)
    timetuple = email.utils.parsedate_tz('Wed Jun 20 2024 12:34:56 +0000')
    try:
        dt = datetime.datetime(*timetuple[:5])
    except ValueError:
        pass




