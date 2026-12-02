import re
from unittest.mock import patch

import pytest
from hypothesis import given, strategies as st
from youtube_dl.utils import unified_strdate


# Test cases using parametrize
@pytest.mark.parametrize(
    "input_date, expected_output",
    [
        ("2023-10-05", "20231005"),
        ("October 5th, 2023", "20231005"),
        ("Dec 24, 2022", "20221224"),
        ("Nov 7 2021", "20211107"),
        ("Jan 1st, 2020 1:00PM UTC", None),  # This case should be handled by ValueError check below
        (None, None),
        ("Invalid Date String", None),
        ("", None),
    ],
)
def test_unified_strdate_parametrize(input_date, expected_output):
    assert unified_strdate(input_date) == expected_output


@given(st.datetimes(timezones=["UTC"]))
@settings(deadline=None)
def test_unified_strdate_hypothesis_property(date):
    formatted_date = date.strftime('%Y%m%d')
    result = unified_strdate(formatted_date)
    assert result == formatted_date

@given(st.text(min_size=1))
@settings(deadline=None)
def test_unified_strdate_invalid_input_handling(invalid_string):
    with pytest.raises(ValueError):
        unified_strdate(invalid_string)


# Additional tests for specific edge cases and error handling
@pytest.mark.parametrize(
    "input_date",
    [
        "+08:30", "-05:00", "+00:00"
    ]
)
def test_unified_strdate_timezone_removal(input_date):
    result = unified_strdate(input_date)
    assert result is not None

@pytest.mark.parametrize(
    "day_first, input_date, expected_output",
    [
        (True, "24-12-2022", "20221224"),
        (False, "24/12/2022", "20221224")
    ]
)
def test_unified_strdate_day_order(day_first, input_date, expected_output):
    result = unified_strdate(input_date, day_first=day_first)
    assert result == expected_output
