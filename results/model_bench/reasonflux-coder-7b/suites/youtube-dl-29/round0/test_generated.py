import pytest
from youtube_dl.utils import unified_strdate


@pytest.mark.parametrize("input_date", [
    ("2015-11-30T14:17:08Z"),
    (None),
    ("  9 October 2017 "),
    ("October   9 ,     2017"),
    ("Sep 12th, 2014 @ 18:12 UTC+2"), # AM/PM and timezone removed
])
def test_unified_strdate(input_date):
    expected = {
        None: None,
        "2015-11-30T14:17:08Z": "20151130",
        "  9 October 2017 ": "20171009",
        "October   9 ,     2017": "20171009",
        "Sep 12th, 2014 @ 18:12 UTC+2": "20140912"
    }[input_date]
    
    assert unified_strdate(input_date) == expected


# Hypothesis tests for `unified_strdate`
try:
    from hypothesis import given, settings
except ImportError:
    pass
else:

    valid_date_strategy = (
        pytest.mark.parametrize("day_first", [True, False]) 
        (given(
            text(alphabet=characters(blacklist_categories=['C', 'Cc']), min_size=6, max_size=20),
            lambda x: True if day_first else False))
    )

    def test_none_input():
        """Test that the function returns None when input is None"""
        result = unified_strdate(None)
        assert not isinstance(result, str), f"Expected none but got {result} of type '{type(result).__name__}'"

    @valid_date_strategy(day_first=True)
    @settings(deadline=None)
    def test_valid_dates(date_as_string):
        try:
            date_obj = datetime.datetime.strptime(unified_strdate(date_as_string), '%Y%m%d')
            # Check it's a proper YYYYMMDD format string by trying to parse back into datetime.
            return
        except ValueError as e:
            raise AssertionError(f'Failed parsing "{unified_strdate(date_as_string)}": {e}') from e
