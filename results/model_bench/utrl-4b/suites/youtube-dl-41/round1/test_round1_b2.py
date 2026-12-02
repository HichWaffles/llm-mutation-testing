import re
from youtube_dl.utils import unified_strdate
import datetime
import email.utils

def test_unified_strdate_mar_5_2023():
    date_str = "Mar 5 2023"
    result = unified_strdate(date_str)
    assert result == "20230305"

def test_unified_strdate_march_5_2023():
    date_str = "March 5 2023"
    result = unified_strdate(date_str)
    assert result == "20230305"

def test_unified_strdate_march_5_23():
    date_str = "March 5 23"
