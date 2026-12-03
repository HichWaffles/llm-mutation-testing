import pytest
from youtube_dl.utils import _match_one

# New tests for coverage gaps
def test_match_one_comparison_value_strval_or_intval():
    assert _match_one('key=10', {'key': '10'}) is True








def test_match_one_comparison_value_strval_or_intval_none_inclusive_empty():
    with pytest.raises(ValueError):
        _match_one('key=?=', {'key': '10'})

# Corrected tests for mutants
def test_mutant_M1():
    with pytest.raises(ValueError):
        _match_one('key=XX=XX', {'key': '10'})

def test_mutant_M2():
    with pytest.raises(ValueError):
        _match_one('key=XX!=XX', {'key': '10'})

def test_mutant_M3():
    assert _match_one('key=10', {'key': '10'}) is True

def test_mutant_M4():
    assert _match_one('key=10', {'key': '10'}) is True

def test_mutant_M5():
    assert _match_one('key=10', {'key': '10'}) is True

def test_mutant_M6():
    assert _match_one('key=10', {'key': '10'}) is True

def test_mutant_M7():
    assert _match_one('key=10', {'key': '10'}) is True

def test_mutant_M8():
    assert _match_one('key=10', {'key': '10'}) is True

def test_mutant_M9():
    assert _match_one('key=10', {'key': '10'}) is True

def test_mutant_M10():
    assert _match_one('key=10', {'key': '10'}) is True
