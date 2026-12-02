import pytest
from youtube_dl.utils import _match_one



def test_match_one_unary_operators():
    assert _match_one('duration', {'duration': 100}) is True
    assert _match_one('!duration', {'duration': None}) is True
    assert _match_one('!duration', {'duration': 100}) is False


