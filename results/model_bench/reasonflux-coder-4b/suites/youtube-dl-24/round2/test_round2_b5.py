import pytest
from youtube_dl.utils import _match_one, parse_filesize


def test_match_one_mutation_M41():
    # Test if mutation using & instead of + affects fileSize parsing
    # Original: m.group('intval') + 'B'
    # Mutant M41 replaces '+' with '&' -> incorrect logic
    filter_part = "50Mi"
    dct = {'filesize': 67108864}
    result = _match_one(filter_part, dct)
    
    assert isinstance(result, bool) and not result






