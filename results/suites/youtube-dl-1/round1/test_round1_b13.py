import pytest
import operator
from youtube_dl.utils import _match_one






def test_match_one_unary_operators():
    assert _match_one('is_available', {'is_available': True})
    assert not _match_one('!is_available', {'is_available': True})






