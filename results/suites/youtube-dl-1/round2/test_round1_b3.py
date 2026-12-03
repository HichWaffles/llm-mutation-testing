import pytest
import operator
from youtube_dl.utils import _match_one


def test_match_one_comparison_operator_number():
    dct = {'size': 100}
    assert _match_one('size>=100', dct) is True
    assert _match_one('size<=100', dct) is True
    assert _match_one('size!=100', dct) is False


@pytest.mark.parametrize("filter_part", [
    'flag',
    '!flag',
])
def test_match_one_unary_operator(filter_part):
    dct = {'flag': True if filter_part == 'flag' else None}
    result = _match_one(filter_part, dct)
    expected = (dct['flag'] and not filter_part.startswith('!')) or \
               ((not dct.get('flag') or dct['flag']) and filter_part.startswith('!'))
    assert result == expected




