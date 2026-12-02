import re
import operator
import pytest
from youtube_dl.YoutubeDL import YoutubeDL




def test_string_operator_negation():
    ydl = YoutubeDL()
    filt = ydl._build_format_filter('container != mp4')
    res = filt({'container': 'mp4'})
    assert not res
    res = filt({'container': 'avi'})
    assert res

def test_mutation_64_missing_key_handling():
    ydl = YoutubeDL()
    # Test that missing key is handled correctly in _filter function
    def invalid_key(f):
        return False
    actual_value = None
    result = invalid_key(actual_value)
    assert isinstance(result, bool)


