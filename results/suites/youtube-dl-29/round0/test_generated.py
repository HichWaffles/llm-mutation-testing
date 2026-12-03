import pytest
from datetime import datetime
from hypothesis import given, strategies as st
from youtube_dl.utils import unified_strdate

# Normal inputs
@given(st.text())
def test_unified_strdate_normal(date_str):
    result = unified_strdate(date_str)
    if result is not None:
        assert isinstance(result, str)

# Edge cases

@given(st.text(alphabet='0123456789', min_size=10, max_size=10))
def test_unified_strdate_valid_format(date_str):
    result = unified_strdate(date_str)
    if result is not None:
        assert result == date_str[:4] + date_str[5:7] + date_str[8:]

@given(st.text(alphabet='0123456789', min_size=11, max_size=11))
def test_unified_strdate_valid_format_with_day_first(date_str):
    result = unified_strdate(date_str, day_first=True)
    if result is not None:
        assert result == date_str[:4] + date_str[5:7] + date_str[8:]

@given(st.text(alphabet='0123456789', min_size=11, max_size=11))
def test_unified_strdate_valid_format_with_month_first(date_str):
    result = unified_strdate(date_str, day_first=False)
    if result is not None:
        assert result == date_str[:4] + date_str[5:7] + date_str[8:]

# Error paths



# Boundary values


# Property tests
@given(st.text(alphabet='0123456789', min_size=8, max_size=10))
def test_unified_strdate_round_trip(date_str):
    result = unified_strdate(date_str)
    if result is not None:
        assert unified_strdate(result) == result
