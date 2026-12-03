import pytest
from youtube_dl.utils import _match_one

def test_match_one_invalid_filesize():
    with pytest.raises(ValueError):
        _match_one('size:1000K', {})


def test_match_one_unsupported_operator():
    with pytest.raises(ValueError):
        _match_one('size:1000Z', {})







def test_match_one_invalid_filesize_suffix():
    with pytest.raises(ValueError):
        _match_one('size:1000X', {})

def test_match_one_empty_filter_part():
    with pytest.raises(ValueError):
        _match_one('', {})

def test_match_one_missing_key():
    assert not _match_one('title:abc', {})



