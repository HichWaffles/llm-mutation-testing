import pytest
import operator
import re
import youtube_dl
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import Mock, patch

# Mock the parse_filesize function for testing
def mock_parse_filesize(value):
    return 100  # For testing purposes, always return 100

# Patch the parse_filesize function in the test
@patch('youtube_dl.YoutubeDL.parse_filesize', new=mock_parse_filesize)
class TestYoutubeDLFormatFilter:
    def test_numeric_filter_width_less_than(self):
        ydl = YoutubeDL()
        filter_func = ydl._build_format_filter("width < 1080")
        fmt = {'width': 1000}
        assert filter_func(fmt) is True
        fmt = {'width': 1080}
        assert filter_func(fmt) is False
        fmt = {'width': 1081}
        assert filter_func(fmt) is False

    def test_numeric_filter_width_less_equal(self):
        ydl = YoutubeDL()
        filter_func = ydl._build_format_filter("width <= 1080")
        fmt = {'width': 1000}
        assert filter_func(fmt) is True
        fmt = {'width': 1080}
        assert filter_func(fmt) is True
        fmt = {'width': 1081}
        assert filter_func(fmt) is False

    def test_numeric_filter_width_greater_than(self):
        ydl = YoutubeDL()
        filter_func = ydl._build_format_filter("width > 1080")
        fmt = {'width': 1000}
        assert filter_func(fmt) is False
        fmt = {'width': 1080}
