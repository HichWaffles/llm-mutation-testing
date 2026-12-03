import pytest
import operator
import re
from youtube_dl.YoutubeDL import YoutubeDL

def test_build_format_filter_invalid_none_inclusive():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('width<100?')

def test_build_format_filter_invalid_none_inclusive_str():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('ext=mp4?')

def test_build_format_filter_invalid_none_inclusive_str_negation():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('ext!=mp4?')

def test_build_format_filter_invalid_none_inclusive_str_negation_str():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('ext!=mp4?mp4')

def test_build_format_filter_invalid_none_inclusive_str_negation_str_str():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('ext!=mp4?mp4?mp4')

def test_build_format_filter_invalid_none_inclusive_str_negation_str_str_str():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('ext!=mp4?mp4?mp4?mp4')

def test_build_format_filter_invalid_none_inclusive_str_negation_str_str_str_str():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('ext!=mp4?mp4?mp4?mp4?mp4')

def test_build_format_filter_invalid_none_inclusive_str_negation_str_str_str_str_str():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('ext!=mp4?mp4?mp4?mp4?mp4?mp4')

def test_build_format_filter_invalid_none_inclusive_str_negation_str_str_str_str_str_str():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('ext!=mp4?mp4?mp4?mp4?mp4?mp4?mp4')

def test_build_format_filter_invalid_none_inclusive_str_negation_str_str_str_str_str_str_str():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('ext!=mp4?mp4?mp4?mp4?mp4?mp4?mp4?mp4')

def test_build_format_filter_invalid_none_inclusive_str_negation_str_str_str_str_str_str_str_str():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('ext!=mp4?mp4?mp4?mp4?mp4?mp4?mp4?mp4?mp4')

def test_build_format_filter_invalid_none_inclusive_str_negation_str_str_str_str_str_str_str_str_str():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('ext!=mp4?mp4?mp4?mp4?mp4?mp4?mp4?mp4?mp4?mp4')

def test_build_format_filter_invalid_none_inclusive_str_negation_str_str_str_str_str_str_str_str_str_str():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('ext!=mp4?mp4?mp4?mp4?mp4?mp4?mp4?mp4?mp4?mp4?mp4')

def test_build_format_filter_invalid_none_inclusive_str_negation_str_str_str_str_str_str_str_str_str_str_str():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter('ext!=mp4?mp4?mp4?mp4?mp4?mp4?mp4?mp4?mp4?mp4?mp4?mp4')
