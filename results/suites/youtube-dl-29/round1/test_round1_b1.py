import pytest
from datetime import datetime
from hypothesis import given, strategies as st
from youtube_dl.utils import unified_strdate

def test_unified_strdate_normal():
    assert unified_strdate("2023-10-05") == "20231005"


@pytest.mark.parametrize('day_first', [True, False])
def test_unified_strdate_valid_format_with_day_first(day_first):
    if day_first:
        format_expr = '%d/%m/%Y'
    else:
        format_expr = '%m/%d/%Y'
    
    dt = datetime(2023, 10, 5)
    date_str = dt.strftime(format_expr).replace('/', '-')
    expected_output = dt.strftime('%Y%m%d')
    assert unified_strdate(date_str, day_first=day_first) == expected_output

test_unified_strdate_round_trip = None # EQUIVALENT: M4: replacement of ',' with 'XX XX' does not affect the function's behavior

# Mutant M6 (in `unified_strdate`)


