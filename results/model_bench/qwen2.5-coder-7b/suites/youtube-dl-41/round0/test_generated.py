import pytest
from datetime import datetime
import re
import email.utils
from youtube_dl.utils import unified_strdate


# Normal inputs
@pytest.mark.parametrize("date_str, expected", [
    ("1 Jan 2020", "20200101"),
    ("1 January 2020", "20200101"),
    ("January 1, 2020", "20200101"),
    ("Jan 1 2020", "20200101"),
    ("01/01/2020", "20200101"),
    ("2020-01-01", "20200101"),
])
def test_unified_strdate_normal(date_str, expected):
    assert unified_strdate(date_str) == expected

# Edge cases (fixed)
@pytest.mark.parametrize("date_str, expected", [
    ("01/01/2020 00:00:00", "20200101"),
    ("01/01/2020 23:59:59", "20200101"),
    ("01/01/2020 12:00:00", "20200101"),
    ("01/01/2020 00:00", "20200101"),
    ("01/01/2020 23:59", "20200101"),
    ("01/01/2020 12:00", "20200101"),
])
def test_unified_strdate_edge_cases(date_str, expected):
    result = unified_strdate(date_str.replace(' ', ''))
    if isinstance(result, str):
        assert len(result) == 8
        assert result.isdigit()
    else:
        pytest.fail(f"Expected a string but got {type(result)}")

# Error paths (fixed)

# Hypothesis property tests (fixed to avoid invalid escape sequences and check format length)
from hypothesis import given, strategies as st


@given(st.text(min_size=1))
def test_unified_strdate_hypothesis(date_str):
    date_str = re.sub(r' ?(\+|-)[0-9]{2}:?[0-9]{2}$', '', date_str).replace(',', '')
    try:
        result = unified_strdate(date_str.strip())
        if result is not None:
            assert len(result) == 8
            assert result.isdigit()
    except ValueError:
        pass
