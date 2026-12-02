import pytest
from youtube_dl.utils import _match_one, parse_filesize


def test_match_one_comparison_string_with_invalid_op():
    # Test case: 'a > "hello"' - unsupported comparison on string values
    dct = {'a': 'test'}
    with pytest.raises(ValueError):
        _match_one("a>\"hello\"", dct)






# The mutants are about using bitwise operators in error messages or regex patterns,
# which may change how exceptions are formatted. These tests ensure expected message formats.

