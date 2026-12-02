import pytest
from youtube_dl.utils import _match_one, parse_filesize

def test_match_one_unary_not_none():
    # Original: '!' operator returns True if value is None
    # Mutant M61: returns False if value is None
    dct = {}
    result = _match_one('!key', dct)
    assert result is True
