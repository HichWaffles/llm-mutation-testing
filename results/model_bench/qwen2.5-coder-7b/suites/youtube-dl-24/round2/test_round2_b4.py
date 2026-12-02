import pytest
from youtube_dl.utils import _match_one, parse_filesize

def test_mutant_m30():
    with pytest.raises(ValueError):
        _match_one('size>100B', {'size': 100})

def test_mutant_m31():
    with pytest.raises(ValueError):
        _match_one('size>100B', {'size': 100})

def test_mutant_m32():
    with pytest.raises(ValueError):
        _match_one('size>100B', {'size': 100})

def test_mutant_m33():
    with pytest.raises(ValueError):
        _match_one('size>100B', {'size': 100})

def test_mutant_m34():
    with pytest.raises(ValueError):
        _match_one('size>100B', {'size': 100})

def test_mutant_m35():
    with pytest.raises(ValueError):
        _match_one('size>100B', {'size': 100})

def test_mutant_m36():
    with pytest.raises(ValueError):
        _match_one('size>100B', {'size': 100})

def test_mutant_m37():
    with pytest.raises(ValueError):
        _match_one('size>100B', {'size': 100})

def test_mutant_m38():
    with pytest.raises(ValueError):
        _match_one('size>100B', {'size': 100})

def test_mutant_m39():
    with pytest.raises(ValueError):
        _match_one('size>100B', {'size': 100})
