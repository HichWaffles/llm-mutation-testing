import pytest
from youtube_dl.YoutubeDL import YoutubeDL
import operator

def test_build_format_filter_valid_keys():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter('width>100')
    assert filter_func({'width': 150}) is True
    assert filter_func({'width': 50}) is False

def test_build_format_filter_invalid_operator():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('width>XX')

def test_build_format_filter_invalid_value():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('width>abc')

def test_build_format_filter_case_insensitive_operator():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter('width>100')
    assert filter_func({'width': 150}) is True
    assert filter_func({'width': 50}) is False


def test_build_format_filter_str_operator():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter('ext=mp4')
    assert filter_func({'ext': 'mp4'}) is True
    assert filter_func({'ext': 'webm'}) is False

def test_build_format_filter_str_negation_operator():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter('ext!=mp4')
    assert filter_func({'ext': 'mp4'}) is False
    assert filter_func({'ext': 'webm'}) is True


def test_build_format_filter_invalid_str_operator():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('XXextXX=mp4')



