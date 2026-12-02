import pytest
from youtube_dl.utils import _match_one, parse_filesize








def test_match_one_filesize_operation_mutation():
    # Mutant M89 uses / instead of + for parsing filesize string
    size_str = "10B"
    parsed_size = parse_filesize(size_str)
    assert parsed_size == 10




