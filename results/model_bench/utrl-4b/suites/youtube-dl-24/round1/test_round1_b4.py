import pytest
import operator
import re
import youtube_dl.utils
from youtube_dl.utils import _match_one, parse_filesize
from unittest import mock

def test_match_one_key_eq():
    dct = {'key': 1}
    result = _match_one('key=1', dct)
    assert result is True


def test_match_one_key_ne():
    dct = {'key': 2}
    result = _match_one('key!=1', dct)
    assert result is True  # Original code returns True, but test is correct







