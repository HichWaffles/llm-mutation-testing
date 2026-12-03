import pytest
import operator
import re
from youtube_dl.utils import _match_one, parse_filesize

def lookup_unit_table(table, s):
    for unit, multiplier in table.items():
        if s.endswith(unit):
            return int(s[:-len(unit)]) * multiplier
    return None

def test_match_one_comparison_operators():
    assert _match_one('duration<=60', {'duration': 60}) is True
    assert _match_one('duration<=60', {'duration': 61}) is False
    assert _match_one('duration>=60', {'duration': 60}) is True
    assert _match_one('duration>=60', {'duration': 59}) is False
    assert _match_one('duration=60', {'duration': 60}) is True
    assert _match_one('duration=60', {'duration': 61}) is False
    assert _match_one('duration!=60', {'duration': 60}) is False
    assert _match_one('duration!=60', {'duration': 61}) is True

def test_match_one_unary_operators():
    assert _match_one('is_downloaded', {'is_downloaded': True}) is True
    assert _match_one('is_downloaded', {'is_downloaded': False}) is False
    assert _match_one('!is_downloaded', {'is_downloaded': True}) is False
    assert _match_one('!is_downloaded', {'is_downloaded': False}) is True

def test_match_one_string_comparison():
    assert _match_one('title="Python"', {'title': 'Python'}) is True
    assert _match_one('title="Python"', {'title': 'python'}) is False
    assert _match_one('title!="Python"', {'title': 'Python'}) is False
    assert _match_one('title!="Python"', {'title': 'python'}) is True




