import pytest
from youtube_dl.utils import _match_one, parse_filesize


def test_match_one_unary_operator_empty():
    # Test empty operator (i.e., just 'key'), expecting whether 'key' is present
    assert _match_one("a", {"a": 1}) is True
    assert _match_one("b", {"a": 1}) is False



    # This scenario may break certain mutants.


# Test comparison operators handling 'none_inclusive' properly when applicable.


# Check how group names are used in regex captures; e.g., for M53-M54 which change group name keys.
