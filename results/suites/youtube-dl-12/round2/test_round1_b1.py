import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def test_build_format_filter_valid_numeric():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter('width>1024')
    assert filter_func({'width': 1025}) is True
    assert filter_func({'width': 1024}) is False
    assert filter_func({'width': 1023}) is False

def test_build_format_filter_valid_string():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter('ext=mp4')
    assert filter_func({'ext': 'mp4'}) is True
    assert filter_func({'ext': 'webm'}) is False

def test_build_format_filter_valid_negation():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter('ext!=mp4')
    assert filter_func({'ext': 'mp4'}) is False
    assert filter_func({'ext': 'webm'}) is True

def test_build_format_filter_invalid_operator():
    with pytest.raises(ValueError):
        ydl = YoutubeDL()
        ydl._build_format_filter('width>1024!')

