import pytest
from youtube_dl.utils import _match_one


# Test normal comparison operators
@pytest.mark.parametrize("filter_part, dct, expected", [
    ("duration<=60", {"duration": 59}, True),
    ("duration<=60", {"duration": 60}, True),
    ("duration<=60", {"duration": 61}, False),
    ("duration>=60", {"duration": 59}, False),
    ("duration>=60", {"duration": 60}, True),
    ("duration>=60", {"duration": 61}, True),
    ("duration=60", {"duration": 60}, True),
    ("duration=60", {"duration": 59}, False),
    ("duration=60", {"duration": 61}, False),
    ("duration!=60", {"duration": 59}, True),
    ("duration!=60", {"duration": 60}, False),
    ("duration!=60", {"duration": 61}, True),
])
def test_match_one_comparison(filter_part, dct, expected):
    assert _match_one(filter_part, dct) == expected

# Test unary operators
@pytest.mark.parametrize("filter_part, dct, expected", [
    ("duration", {"duration": 60}, True),
    ("!duration", {"duration": 60}, False),
    ("!duration", {}, True),
])
def test_match_one_unary(filter_part, dct, expected):
    assert _match_one(filter_part, dct) == expected


# Test string comparison with none_inclusive operator
