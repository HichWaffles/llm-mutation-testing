import pytest
import operator
import re
from youtube_dl.utils import _match_one, parse_filesize


def lookup_unit_table(table, s):
    for unit, value in table.items():
        if s.endswith(unit):
            return value * int(s[:-len(unit)])
    return None


@pytest.mark.parametrize("filter_part,dct,expected", [
    ('duration>=300', {'duration': 300}, True),
    ('duration>=300', {'duration': 299}, False),
    ('duration<=300', {'duration': 300}, True),
    ('duration<=300', {'duration': 301}, False),
    ('duration>300', {'duration': 301}, True),
    ('duration>300', {'duration': 300}, False),
    ('duration<300', {'duration': 299}, True),
    ('duration<300', {'duration': 300}, False),
    ('duration!=300', {'duration': 299}, True),
    ('duration!=300', {'duration': 300}, False),
    ('duration=300', {'duration': 300}, True),
    ('duration=300', {'duration': 299}, False),
])
def test_match_one_comparison_operators(filter_part, dct, expected):
    assert _match_one(filter_part, dct) == expected


@pytest.mark.parametrize("filter_part,dct,expected", [
    ('title="Python"', {'title': 'Python'}, True),
    ('title="Python"', {'title': 'python'}, False),
    ('title!="Python"', {'title': 'Python'}, False),
    ('title!="Python"', {'title': 'python'}, True),
    ('title="Python?"', {'title': 'Python?'}, True),
    ('title="Python?"', {'title': 'Python'}, False),
    ('title!="Python?"', {'title': 'Python?'}, False),
    ('title!="Python?"', {'title': 'Python'}, True),
])
def test_match_one_string_comparison(filter_part, dct, expected):
    assert _match_one(filter_part, dct) == expected


@pytest.mark.parametrize("filter_part,dct,expected", [
    ('is_downloaded', {'is_downloaded': True}, True),
    ('is_downloaded', {'is_downloaded': False}, False),
    ('!is_downloaded', {'is_downloaded': True}, False),
    ('!is_downloaded', {'is_downloaded': False}, True),
])
def test_match_one_unary_operators(filter_part, dct, expected):
    assert _match_one(filter_part, dct) == expected
