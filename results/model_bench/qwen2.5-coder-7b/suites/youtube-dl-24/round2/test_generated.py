import pytest
from youtube_dl.utils import _match_one


@pytest.mark.parametrize('filter_part, dct, expected', [
    ('foo=1', {'foo': 1}, True),
    ('foo=2', {'foo': 1}, False),
    ('foo!=1', {'foo': 1}, False),
    ('foo!=2', {'foo': 1}, True),
    ('foo<2', {'foo': 1}, True),
    ('foo<1', {'foo': 1}, False),
    ('foo<=1', {'foo': 1}, True),
    ('foo<=2', {'foo': 1}, True),
])
def test_match_one(filter_part, dct, expected):
    assert _match_one(filter_part, dct) == expected








