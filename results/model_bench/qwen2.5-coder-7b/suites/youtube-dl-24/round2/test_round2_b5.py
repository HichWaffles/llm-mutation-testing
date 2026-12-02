import pytest
from youtube_dl.utils import _match_one




def test_match_one_valid_str_eq():
    assert _match_one('bar=hello', {'bar': 'hello'})
    assert not _match_one('bar?!=world', {'bar': None})





