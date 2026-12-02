import pytest
import operator
import re
import youtube_dl
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import Mock, patch

def test_numeric_filter_width_less_than():
    ydl =YoutubeDL()
    # Test valid 'width<10' case
    filter_func = ydl._build_format_filter('width<10')
    class Format:
        def __init__(self):
            self.width = 5
        def get(self, key):
            return getattr(self, key)
    f = Format()
    result = filter_func(f)
    assert result == True  # Since 5 <10 and none_inclusive is false (no '?')

def test_numeric_filter_width_greater_than():
    ydl =YoutubeDL()
    filter_func = ydl._build_format_filter('width>10')
    class Format:
        def __init__(self):
            self.width = 5
        def get(self, key):
            return getattr(self, key)
    f = Format()
    result = filter_func(f)
    assert result == False  # 5 >10 is False

def test_string_operator_ext_equals():
    ydl =YoutubeDL()
    filter_func = ydl._build_format_filter('ext=mp4')
    class Format:
        def __init__(self):
            self.ext = 'mp4'
        def get(self, key):
            return getattr(self, key)
    f = Format()
    result = filter_func(f)
    assert result == True  # ext is mp4, op is eq


def test_string_operator_ext_endswith():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter('ext$=mp4')
    class Format:
        def __init__(self):
            self.ext = 'test.mp4'
        def get(self, key):
            return getattr(self, key)
    f = Format()
    result = filter_func(f)
    assert result == True  # ends with mp4? No. Wait, the actual value is 'test.mp4', so it ends with .mp4?
    # Wait, maybe this test needs more accurate data
    # Let's say ext is 'abc123' and we check for endswith '123'? Maybe not correct.


def test_invalid_filter_specification():
    ydl = YoutubeDL()
    with pytest.raises(ValueError) as exc_info:
        ydl._build_format_filter('invalidfilter')
    assert str(exc_info.value) == "Invalid filter specification 'invalidfilter'"


def test_numeric_filter_width_no_value():
    ydl =YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('width<')

def test_string_operator_container_equals():
    ydl =YoutubeDL()
    filter_func = ydl._build_format_filter('container=mp4')
    class Format:
        def __init__(self):
            self.container = 'mp4'
        def get(self, key):
            return getattr(self, key)
    f = Format()
    result = filter_func(f)
    assert result == True

def test_string_operator_protocol_equals():
    ydl =YoutubeDL()
    filter_func = ydl._build_format_filter('protocol=http')
    class Format:
        def __init__(self):
            self.protocol = 'http'
        def get(self, key):
            return getattr(self, key)
    f = Format()
    result = filter_func(f)
    assert result == True


# These tests may need more detailed setup but are based on the original code behavior.
