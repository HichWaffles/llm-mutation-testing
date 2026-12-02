import re
from datetime import datetime
import email.utils
import pytest
from youtube_dl.utils import unified_strdate



@pytest.mark.parametrize("date_str", [
    "2023-10-01T12:00:00.000Z",  # M29
])
def test_unified_strdate_m29(date_str):
    assert unified_strdate(date_str) == "20231001"
