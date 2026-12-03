import pytest
from youtube_dl.utils import _match_one

def test_match_one_invalid_filesize():
    with pytest.raises(ValueError):
        _match_one('size:>100M', {'size': '100'})


def test_match_one_unsupported_operator():
    with pytest.raises(ValueError):
        _match_one('duration:>100', {'duration': 90})



def test_match_one_invalid_operator():
    with pytest.raises(ValueError):
        _match_one('size:<>100', {'size': 100})


def test_match_one_invalid_filesize_suffix():
    with pytest.raises(ValueError):
        _match_one('size:>100X', {'size': 100})






def test_match_one_invalid_key():
    with pytest.raises(ValueError):
        _match_one('invalid_key:>100', {'size': 100})


def test_match_one_empty_string_key():
    with pytest.raises(ValueError):
        _match_one(':>100', {'size': 100})





def test_match_one_empty_string_key_none_inclusive():
    with pytest.raises(ValueError):
        _match_one(':>?', {'size': 100})
