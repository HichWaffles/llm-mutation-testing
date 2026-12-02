import pytest
from youtube_dl.utils import _match_one, parse_filesize


def test_match_one_compare_str_op():
    # Test comparison against str field: op is '=', valid
    filter_part = "a=abc"
    dct = {"a": "abc"}
    result = _match_one(filter_part, dct)
    assert result == True  # '=' should match exactly as string value

    # Test comparison with '>' on str field - should raise error
    with pytest.raises(ValueError):
        _match_one("a>1", {"a": "hello"})










# EQUIVALENT: M14: No exception raised for unsupported operators on strings. This would change the behavior of this function but existing tests may cover other aspects.
