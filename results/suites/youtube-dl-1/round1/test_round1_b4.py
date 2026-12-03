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
    dct = {'title': 'Example'}
    assert _match_one('title="Example"', dct) == True
    assert _match_one('title!="Example"', dct) == False
    assert _match_one('title="example"', dct) == False
    assert _match_one('title!="example"', dct) == True

def test_match_one_unary_operators():
    dct = {'is_available': True}
    assert _match_one('is_available', dct) == True
    assert _match_one('!is_available', dct) == False
    dct = {'is_available': False}
    assert _match_one('is_available', dct) == False
    assert _match_one('!is_available', dct) == True




def test_match_one_mutant_M31():
    with pytest.raises(ValueError):
        _match_one('size>1000', {'size': '1024'})

def test_match_one_mutant_M32():
    with pytest.raises(ValueError):
        _match_one('size>1000', {'size': '1024'})

def test_match_one_mutant_M33():
    with pytest.raises(ValueError):
        _match_one('size>1000', {'size': '1024'})

def test_match_one_mutant_M34():
    with pytest.raises(ValueError):
        _match_one('size>1000', {'size': '1024'})

def test_match_one_mutant_M35():
    with pytest.raises(ValueError):
        _match_one('size>1000', {'size': '1024'})

def test_match_one_mutant_M36():
    with pytest.raises(ValueError):
        _match_one('size>1000', {'size': '1024'})

def test_match_one_mutant_M37():
    with pytest.raises(ValueError):
        _match_one('size>1000', {'size': '1024'})

def test_match_one_mutant_M38():
    with pytest.raises(ValueError):
        _match_one('size>1000', {'size': '1024'})

def test_match_one_mutant_M39():
    with pytest.raises(ValueError):
        _match_one('size>1000', {'size': '1024'})

def test_match_one_mutant_M40():
    with pytest.raises(ValueError):
        _match_one('size>1000', {'size': '1024'})
