import pytest
from youtube_dl.utils import _match_one

def test_match_one_comparison_operators():
    dct = {'size': 1024}
    assert _match_one('size<1024', dct) is False
    assert _match_one('size<=1024', dct) is True
    assert _match_one('size>1024', dct) is False
    assert _match_one('size>=1024', dct) is True
    assert _match_one('size=1024', dct) is True
    assert _match_one('size!=1024', dct) is False


def test_match_one_string_comparison():
    dct = {'name': 'example'}
    assert _match_one('name=example', dct) is True
    assert _match_one('name!=example', dct) is False
    assert _match_one('name=Example', dct) is False  # Case-sensitive



def test_match_one_invalid_unit():
    with pytest.raises(ValueError):
        _match_one('size=1024X', {})


def test_match_one_case_insensitive_operators():
    dct = {'size': 1024}
    assert _match_one('size<1024', dct) is False
    assert _match_one('size<=1024', dct) is True
    assert _match_one('size>1024', dct) is False
    assert _match_one('size>=1024', dct) is True
    assert _match_one('size=1024', dct) is True
    assert _match_one('size!=1024', dct) is False
