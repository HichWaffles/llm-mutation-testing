import pytest
from youtube_dl.utils import _match_one


def test_match_one_m11():
    dct = {'size': '100M'}
    with pytest.raises(ValueError):
        _match_one('size>=100M?', dct)

def test_match_one_m12():
    dct = {'size': '100M'}
    with pytest.raises(ValueError):
        _match_one('size>=100M?', dct)

def test_match_one_m13():
    dct = {'size': '100M'}
    with pytest.raises(ValueError):
        _match_one('size>=100M?', dct)

def test_match_one_m14():
    dct = {'size': '100M'}
    with pytest.raises(ValueError):
        _match_one('size>=100M?', dct)

def test_match_one_m15():
    dct = {'size': '100M'}
    with pytest.raises(ValueError):
        _match_one('size>=100M?', dct)

def test_match_one_m16():
    dct = {'size': '100M'}
    with pytest.raises(ValueError):
        _match_one('size>=100M?', dct)

def test_match_one_m17():
    dct = {'size': '100M'}
    with pytest.raises(ValueError):
        _match_one('size>=100M?', dct)

def test_match_one_m18():
    dct = {'size': '100M'}
    with pytest.raises(ValueError):
        _match_one('size>=100M?', dct)

def test_match_one_m19():
    dct = {'size': '100M'}
    with pytest.raises(ValueError):
        _match_one('size>=100M?', dct)
