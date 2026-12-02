import re
from datetime import datetime
import email.utils
import pytest
from youtube_dl.utils import unified_strdate


def test_unified_strdate_utc_offset_removal():
    assert unified_strdate("2020-01-01 +01:00") == "20200101"









def test_unified_strdate_none_case():
    assert unified_strdate("Invalid date") is None


def test_unified_strdate_coverage_gap():
    assert unified_strdate("2020-01-01") == "20200101"
