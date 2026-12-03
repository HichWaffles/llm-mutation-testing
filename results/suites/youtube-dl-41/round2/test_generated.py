import pytest
from datetime import datetime
import re
import email.utils
from youtube_dl.utils import unified_strdate




def test_unified_strdate_utc_offset():
    assert unified_strdate('2020-01-10T12:34:56+00:00') == '20200110'
    assert unified_strdate('2020-01-10T12:34:56-00:00') == '20200110'

