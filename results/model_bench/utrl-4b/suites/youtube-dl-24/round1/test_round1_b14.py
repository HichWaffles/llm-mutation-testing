import pytest
import operator
import re
import youtube_dl.utils
from youtube_dl.utils import _match_one, parse_filesize
from unittest import mock

def test_match_one_key_eq_value_present():
    dct = {'key': 1}
    result = _match_one('key=1', dct)
    assert result is True


def test_match_one_key_ge_value_present():
    dct = {'key': 1}
    result = _match_one('key>=1', dct)
    assert result is True  # 1 >= 1 is True

def test_match_one_key_ge_value_less():
    dct = {'key': 0}
    result = _match_one('key>=1', dct)
    assert result is False  # 0 >= 1 is False

def test_match_one_key_gt_value_present():
    dct = {'key': 2}
    result = _match_one('key>1', dct)
    assert result is True  # 2 > 1 is True

def test_match_one_key_gt_value_equal():
    dct = {'key': 1}
    result = _match_one('key>1', dct)
    assert result is False  # 1 > 1 is False

def test_match_one_key_lt_value_present():
    dct = {'key': 1}
    result = _match_one('key<1', dct)
    assert result is False  # 1 < 1 is False
