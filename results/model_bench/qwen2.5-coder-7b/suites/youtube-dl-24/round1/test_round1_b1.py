import pytest
from youtube_dl.utils import _match_one, parse_filesize

def test_match_one_comparison_operators():
    assert _match_one('duration>100', {'duration': 150}) == True
    assert _match_one('duration<=100', {'duration': 100}) == True
    assert _match_one('duration<100', {'duration': 50}) == True
    assert _match_one('duration>=100', {'duration': 100}) == True
    assert _match_one('duration=100', {'duration': 100}) == True
    assert _match_one('duration!=100', {'duration': 50}) == True


def test_match_one_none_inclusive():
    assert _match_one('duration>?100', {'duration': 150}) == True
    assert _match_one('duration<=?100', {'duration': 100}) == True
    assert _match_one('duration<?100', {'duration': 50}) == True
    assert _match_one('duration>=?100', {'duration': 100}) == True
    assert _match_one('duration=?100', {'duration': 100}) == True
    assert _match_one('duration!=?100', {'duration': 50}) == True

def test_match_one_invalid_operator():
    with pytest.raises(ValueError):
        _match_one('duration>XX100XX', {'duration': 150})

def test_match_one_case_insensitivity():
    assert _match_one('duration>100', {'duration': 150}) == True
    assert _match_one('duration>100', {'duration': 150}) == True

def test_match_one_unary_operators():
    assert _match_one('duration', {'duration': 150}) == True
    assert _match_one('!duration', {'duration': None}) == True

def test_match_one_invalid_filter_part():
    with pytest.raises(ValueError):
        _match_one('XXduration>100XX', {'duration': 150})


def test_match_one_invalid_filesize():
    with pytest.raises(ValueError):
        _match_one('size>100X', {'size': 1024 * 1024 * 100})
    with pytest.raises(ValueError):
        _match_one('size>100', {'size': '1024 * 1024 * 100'})

def test_match_one_none_value():
    assert _match_one('duration', {'duration': None}) == False
    assert _match_one('!duration', {'duration': 150}) == False



def test_match_one_unary_operator_none_value():
    assert _match_one('duration', {'duration': None}) == False
    assert _match_one('!duration', {'duration': 150}) == False

def test_match_one_invalid_filter_part_none_inclusive():
    with pytest.raises(ValueError):
        _match_one('XXduration>?100XX', {'duration': 150})

def test_match_one_case_insensitivity_none_inclusive():
    assert _match_one('duration>?100', {'duration': 150}) == True
    assert _match_one('duration>?100', {'duration': 150}) == True


def test_match_one_invalid_filesize_none_inclusive():
    with pytest.raises(ValueError):
        _match_one('size>?100X', {'size': 1024 * 1024 * 100})
    with pytest.raises(ValueError):
        _match_one('size>?100', {'size': '1024 * 1024 * 100'})

def test_match_one_none_value_none_inclusive():
    assert _match_one('duration', {'duration': None}) == False
    assert _match_one('!duration', {'duration': 150}) == False


def test_match_one_unary_operator_none_value_none_inclusive():
    assert _match_one('duration', {'duration': None}) == False
    assert _match_one('!duration', {'duration': 150}) == False

def test_match_one_invalid_filter_part_none_inclusive_none_inclusive():
    with pytest.raises(ValueError):
        _match_one('XXduration>?100XX', {'duration': 150})

def test_match_one_case_insensitivity_none_inclusive_none_inclusive():
    assert _match_one('duration>?100', {'duration': 150}) == True
