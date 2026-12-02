import pytest
from youtube_dl.utils import _match_one, parse_filesize






def test_match_one_comparison_greater_than_integer():
    # Greater than comparison using integer
    assert not _match_one('age > 20', {'age': 18})
    assert _match_one('age > 18', {'age': 19})


def test_match_one_comparison_less_than_integer():
    # Less than comparison using integer
    assert _match_one('age < 30', {'age': 25})
    assert not _match_one('age < 25', {'age': 25})


