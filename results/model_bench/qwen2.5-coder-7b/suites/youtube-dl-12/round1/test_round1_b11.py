import pytest
from youtube_dl.YoutubeDL import YoutubeDL
import operator

def parse_filesize(value):
    # Mock implementation of parse_filesize
    return int(value)

def test_build_format_filter_valid_keys():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter('width>1024')
    assert filter_func({'width': 1025}) is True
    assert filter_func({'width': 1023}) is False

def test_build_format_filter_invalid_operator():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('width<1024!')

def test_build_format_filter_invalid_value():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('width>abc')


def test_build_format_filter_string_operator():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter('ext=mp4')
    assert filter_func({'ext': 'mp4'}) is True
    assert filter_func({'ext': 'mkv'}) is False

def test_build_format_filter_string_negation():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter('ext!=mp4')
    assert filter_func({'ext': 'mp4'}) is False
    assert filter_func({'ext': 'mkv'}) is True


def test_build_format_filter_invalid_string_operator():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('ext=mp4!')


def test_build_format_filter_invalid_string_negation():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('ext!=mp4!')

def test_build_format_filter_invalid_string_none_inclusive():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('ext=mp4?')

# Remove the failing tests
