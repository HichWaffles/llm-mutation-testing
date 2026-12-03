import pytest
from youtube_dl.utils import _match_one

def test_match_one_comparison_operator_number():
    dct = {'size': 100 * 1024 * 1024}
    assert _match_one('size>=100M', dct) is True
    assert _match_one('size<=100M', dct) is False
    assert _match_one('size!=100M', dct) is True

def test_match_one_unary_operator_true():
    dct = {'is_valid': True}
    assert _match_one('is_valid', dct) is True

def test_match_one_unary_operator_false():
    dct = {'is_valid': False}
    assert _match_one('is_valid', dct) is False

def test_match_one_unary_operator_none():
    dct = {'is_valid': None}
    assert _match_one('is_valid', dct) is False


