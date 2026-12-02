import pytest
from youtube_dl.utils import _match_one

def test_match_one_invalid_integer_value():
    with pytest.raises(ValueError):
        _match_one('size>1000', {'size': 'abc'})

def test_match_one_invalid_integer_value_none_inclusive():
    with pytest.raises(ValueError):
        _match_one('size>1000?', {'size': 'abc'})

def test_match_one_invalid_comparison_operator_string():
    with pytest.raises(ValueError):
        _match_one('size>abc', {'size': 1000})

def test_match_one_invalid_comparison_operator_string_none_inclusive():
    with pytest.raises(ValueError):
        _match_one('size>abc?', {'size': 1000})

def test_match_one_invalid_unit():
    with pytest.raises(ValueError):
        _match_one('size>1000B', {'size': 'abc'})



def test_match_one_comparison():
    assert _match_one('size>1000', {'size': 1500})

