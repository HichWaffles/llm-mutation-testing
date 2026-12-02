import pytest
from youtube_dl.utils import _match_one, parse_filesize


def test_match_one_comparison_greater_than_integer():
    # Test normal operation when the op is '>' and both are integers
    assert _match_one("a>10", {"a": 20}) == True
    assert _match_one("a>10", {"a": 9}) == False
    assert _match_one("a>=10", {"a": 10}) == True


def test_match_one_comparison_less_than_integer():
    # Test normal operation with '<'
    assert _match_one("a<10", {"a": 8}) == True
    assert _match_one("a<=10", {"a": 10}) == True
    assert _match_one("a<5", {"a": 6}) == False














