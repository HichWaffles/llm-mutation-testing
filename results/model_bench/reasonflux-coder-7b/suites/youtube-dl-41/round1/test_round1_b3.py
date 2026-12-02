import re
from datetime import datetime
import email.utils
import pytest
from youtube_dl.utils import unified_strdate


@pytest.mark.parametrize("date_str", [
    "",  # Empty string
    "invalid date",  # Invalid format
    "2023-10-01 12:00:00X",  # Invalid format
    "2023-10-01T12:00:00ZXX",  # Invalid format
    "2023-10-01T12:00:00.000ZXX",  # Invalid format
    "2023-10-01T12:00:00.000000ZXX",  # Invalid format
    "2023-10-01T12:00:00.0000000ZXX",  # Invalid format
    "2023-10-01T12:00:00.000000000ZXX",  # Invalid format
    "2023-10-01T12:00:00.0000000000ZXX",  # Invalid format
    "2023-10-01T12:00:00.00000000000ZXX",  # Invalid format
    "2023-10-01T12:00:00.000000000000ZXX",  # Invalid format
])
def test_unified_strdate_invalid_dates(date_str):
    assert unified_strdate(date_str) is None
