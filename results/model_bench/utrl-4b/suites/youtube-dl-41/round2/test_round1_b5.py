import re
from youtube_dl.utils import unified_strdate
import datetime
import email.utils






def test_unified_strdate_feb_29_2020():
    # February 29, 2020 (leap year)
    result = unified_strdate("Feb 29 2020")
    assert result == '20200229'

def test_unified_strdate_december_31_2022():
    result = unified_strdate("December 31 2022")
    assert result == '20221231'
