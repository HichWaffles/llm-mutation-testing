import pytest
import operator
import re
import youtube_dl.utils
from youtube_dl.utils import _match_one, parse_filesize
from unittest import mock

def test_match_one_key_equals_intval():
    dct = {'key': 100}
    with pytest.raises(ValueError):
        _match_one('key=100B', dct)

def test_match_one_key_equals_intval_no_B():
    dct = {'key': 100}
    result = _match_one('key=100', dct)
    assert result is True

def test_match_one_key_equals_strval():
    dct = {'key': 'abc'}
    result = _match_one('key=abc', dct)
    assert result is True


def test_match_one_key_not_equals_intval():
    dct = {'key': 100}
    with pytest.raises(ValueError):
        _match_one('key!=100B', dct)

def test_match_one_key_not_equals_intval_no_B():
    dct = {'key': 100}
