import pytest
import operator
import re
from youtube_dl.utils import _match_one, parse_filesize

def lookup_unit_table(unit_table, s):
    for unit, value in unit_table.items():
        if s.endswith(unit):
            try:
                multiplier = int(s[:-len(unit)])
            except ValueError:
                multiplier = 1
            return multiplier * value
    return None


def test_match_one_unary_operators():
    dct = {'is_available': True}
    assert _match_one('is_available', dct) is True
    assert _match_one('!is_available', dct) is False
    dct = {'is_available': False}
    assert _match_one('is_available', dct) is False
    assert _match_one('!is_available', dct) is True


def test_match_one_string_comparison():
    dct = {'name': 'example'}
    assert _match_one('name=example', dct) is True
    assert _match_one('name!=example', dct) is False
    assert _match_one('name!=other', dct) is True



