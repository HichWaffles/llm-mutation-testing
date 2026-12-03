import pytest
from youtube_dl.utils import _match_one

def test_match_one_invalid_filesize():
    with pytest.raises(ValueError):
        _match_one('size:1000X', {})

def test_match_one_unary_operators():
    assert _match_one('!title', {'title': None})
    assert not _match_one('!title', {'title': 'example'})

def test_match_one_unsupported_operator():
    with pytest.raises(ValueError):
        _match_one('size:1000%', {})



def test_match_one_unary_operators_invalid():
    with pytest.raises(ValueError):
        _match_one('title:', {})

def test_match_one_invalid_filter_part():
    with pytest.raises(ValueError):
        _match_one('size:1000', {'size': 'abc'})


def test_match_one_invalid_filesize_suffix():
    with pytest.raises(ValueError):
        _match_one('size:1000X', {})

def test_match_one_empty_filter_part():
    with pytest.raises(ValueError):
        _match_one('', {})


def test_match_one_comparison_with_string_and_number():
    with pytest.raises(ValueError):
        _match_one('size:>1000', {'size': '1500'})


def test_match_one_int_comparison_invalid():
    with pytest.raises(ValueError):
        _match_one('size:>1000', {'size': 'abc'})


def test_match_one_unary_operator():
    assert _match_one('!title', {'title': None})
    assert not _match_one('!title', {'title': 'example'})

def test_match_one_unsupported_operator():
    with pytest.raises(ValueError):
        _match_one('size:1000%', {})

def test_match_one_empty_string_key():
    with pytest.raises(ValueError):
        _match_one('size:>1000', {'': 1500})

