import pytest
from youtube_dl.utils import _match_one


def test_match_one_unary_operators():
    assert _match_one('title', {'title': 'example'}) is True
    assert _match_one('!title', {'title': 'example'}) is False
    assert _match_one('!title', {'title': None}) is True
    assert _match_one('title', {'title': None}) is False

def test_match_one_unsupported_operator():
    with pytest.raises(ValueError) as excinfo:
        _match_one('size<100K', {'size': '100K'})
    assert str(excinfo.value) == 'Operator < does not support string values!'






def test_match_one_comparison_with_string_and_number():
    with pytest.raises(ValueError) as excinfo:
        _match_one('size<100K', {'size': '100K'})
    assert str(excinfo.value) == 'Operator < does not support string values!'


