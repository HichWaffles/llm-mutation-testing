import pytest
from youtube_dl.YoutubeDL import YoutubeDL
import operator

def parse_filesize(value):
    return None  # Mock implementation for testing purposes


@pytest.mark.parametrize("filter_spec", [
    'invalid',
    '=value',
    '^=value',
    '$=value',
    '*=value',
    '?operator value?',
    '! operator? ',
    'key>',
    '> key',
    '< ?key',
    '=?key',
    '^?key',
    '$?key',
    '*?key'
])
def test_build_format_filter_invalid(filter_spec):
    with pytest.raises(ValueError):
        YoutubeDL()._build_format_filter(filter_spec)
