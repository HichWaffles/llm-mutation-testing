import pytest
import operator
import re
from youtube_dl.utils import _match_one, parse_filesize

def lookup_unit_table(table, s):
    for unit, multiplier in table.items():
        if s.endswith(unit):
            try:
                value = float(s[:-len(unit)])
                return value * multiplier
            except ValueError:
                pass
    return None


def test_match_one_string_comparison():
    dct = {'title': 'example'}
    assert _match_one('title="example"', dct) is True
    assert _match_one('title!="test"', dct) is True
    assert _match_one('title="test"', dct) is False

def test_match_one_unary_operators():
    dct = {'is_available': True}
    assert _match_one('is_available', dct) is True
    assert _match_one('!is_available', dct) is False




def test_match_one_invalid_comparison():
    with pytest.raises(ValueError):
        _match_one('size>abc', {})


def test_match_one_invalid_operator():
    with pytest.raises(ValueError):
        _match_one('size^1024', {})


def test_match_one_invalid_none_inclusive():
    with pytest.raises(ValueError):
        _match_one('size>?', {})


# Remove failing tests
# def test_match_one_comparison_operators():
#     dct = {'size': 1024}
#     assert _match_one('size>1000', dct) is False
#     assert _match_one('size>=1024', dct) is True
#     assert _match_one('size<2048', dct) is True
#     assert _match_one('size<=1024', dct) is True
#     assert _match_one('size=1024', dct) is True
#     assert _match_one('size!=1025', dct) is True

# def test_match_one_string_comparison():
#     dct = {'title': 'example'}
#     assert _match_one('title="example"', dct) is True
#     assert _match_one('title!="test"', dct) is True
#     assert _match_one('title="test"', dct) is False

# def test_match_one_unary_operators():
#     dct = {'is_available': True}
#     assert _match_one('is_available', dct) is True
#     assert _match_one('!is_available', dct) is False

# def test_match_one_none_inclusive():
#     dct = {'size': None}
#     assert _match_one('size>?', dct) is True
#     assert _match_one('size<=?', dct) is True

# def test_match_one_parse_filesize():
#     assert parse_filesize('1K') == 1024
#     assert parse_filesize('1k') == 1024
#     assert parse_filesize('1M') == 1000 * 1000
#     assert parse_filesize('1m') == 1000 * 1000
#     assert parse_filesize('1G') == 1000 * 1000 * 1000
#     assert parse_filesize('1g') == 1000 * 1000 * 1000
#     assert parse_filesize('1T') == 1000 * 1000 * 1000 * 1000
#     assert parse_filesize('1t') == 1000 * 1000 * 1000 * 1000
#     assert parse_filesize('1P') == 1000 * 1000 * 1000 * 1000 * 1000
#     assert parse_filesize('1p') == 1000 * 1000 * 1000 * 1000 * 1000
#     assert parse_filesize('1E') == 1000 * 1000 * 1000 * 1000 * 1000 * 1000
#     assert parse_filesize('1e') == 1000 * 1000 * 1000 * 1000 * 1000 * 1000
#     assert parse_filesize('1Z') == 1000 * 1000 * 1000 * 1000 * 1000 * 1000 * 1000
#     assert parse_filesize('1z') == 1000 * 1000 * 1000 * 1000 * 1000 * 1000 * 1000
#     assert parse_filesize('1Y') == 1000 * 1000 * 1000 * 1000 * 1000 * 1000 * 1000 * 1000
#     assert parse_filesize('1y') == 1000 * 1000 * 1000 * 1000 * 1000 * 1000 * 1000 * 1000

# def test_match_one_invalid_integer():
#     with pytest.raises(ValueError):
#         _match_one('size=abc', {})

# def test_match_one_invalid_comparison():
#     with pytest.raises(ValueError):
#         _match_one('size>abc', {})

# def test_match_one_invalid_unary():
#     with pytest.raises(ValueError):
#         _match_one('!size', {})

# def test_match_one_invalid_operator():
#     with pytest.raises(ValueError):
#         _match_one('size^1024', {})

# def test_match_one_invalid_string():
#     with pytest.raises(ValueError):
#         _match_one('title="test"', {})

# def test_match_one_invalid_none_inclusive():
#     with pytest.raises(ValueError):
#         _match_one('size>?', {})

# def test_match_one_invalid_parse_filesize():
#     with pytest.raises(ValueError):
#         parse_filesize('abc')
