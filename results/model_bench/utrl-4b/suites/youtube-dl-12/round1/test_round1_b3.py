import pytest
import operator
import re
import youtube_dl
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import Mock, patch

def test_numeric_filter_width_less_than():
    # Test original code: "width < 100" should return a filter function that compares width < 100
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("width < 100")
    # Mock a format with width 50
    format_info = Mock(get=lambda k: 50 if k == 'width' else None)
    result = filter_func(format_info)
    assert result is True  # Since 50 < 100, it should return True
    # Mock a format with width 150
    format_info = Mock(get=lambda k: 150 if k == 'width' else None)
    result = filter_func(format_info)
    assert result is False  # 150 < 100 is False

def test_numeric_filter_width_less_equal():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("width <= 100")
    format_info = Mock(get=lambda k: 50 if k == 'width' else None)
    result = filter_func(format_info)
    assert result is True  # 50 <= 100 is True
    format_info = Mock(get=lambda k: 100 if k == 'width' else None)
    result = filter_func(format_info)
    assert result is True  # 100 <= 100 is True
    format_info = Mock(get=lambda k: 150 if k == 'width' else None)
    result = filter_func(format_info)
    assert result is False  # 150 <= 100 is False

def test_numeric_filter_width_greater_than():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("width > 100")
    format_info = Mock(get=lambda k: 50 if k == 'width' else None)
    result = filter_func(format_info)
    assert result is False  # 50 > 100 is False
    format_info = Mock(get=lambda k: 150 if k == 'width' else None)
    result = filter_func(format_info)
    assert result is True  # 150 > 100 is True

def test_string_filter_ext_equal():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("ext = mp4")
    format_info = Mock(get=lambda k: "mp4" if k == 'ext' else None)
    result = filter_func(format_info)
    assert result is True  # "mp4" == "mp4" is True
    format_info = Mock(get=lambda k: "mp3" if k == 'ext' else None)
    result = filter_func(format_info)
    assert result is False  # "mp3" == "mp4" is False

def test_string_filter_ext_startswith():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("ext ^= mp4")
    format_info = Mock(get=lambda k: "mp4" if k == 'ext' else None)
    result = filter_func(format_info)
    assert result is True  # "mp4" starts with "mp4"
    format_info = Mock(get=lambda k: "mp3" if k == 'ext' else None)
    result = filter_func(format_info)
    assert result is False  # "mp3" starts with "mp4" is False
    format_info = Mock(get=lambda k: "mp4a" if k == 'ext' else None)
    result = filter_func(format_info)
    assert result is True  # "mp4a" starts with "mp4"

def test_string_filter_ext_endswith():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("ext $= mp4")
    format_info = Mock(get=lambda k: "mp4" if k == 'ext' else None)
    result = filter_func(format_info)
    assert result is True  # "mp4" ends with "mp4"
    format_info = Mock(get=lambda k: "mp3" if k == 'ext' else None)
    result = filter_func(format_info)
    assert result is False  # "mp3" ends with "mp4" is False
    format_info = Mock(get=lambda k: "abcmp4" if k == 'ext' else None)
    result = filter_func(format_info)
    assert result is True  # "abcmp4" ends with "mp4"

def test_string_filter_ext_contains():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("ext *= mp4")
    format_info = Mock(get=lambda k: "mp4" if k == 'ext' else None)
    result = filter_func(format_info)
    assert result is True  # "mp4" contains "mp4"
    format_info = Mock(get=lambda k: "mp3" if k == 'ext' else None)
    result = filter_func(format_info)
    assert result is False  # "mp3" contains "mp4" is False
    format_info = Mock(get=lambda k: "mp4abc" if k == 'ext' else None)
    result = filter_func(format_info)
    assert result is True  # "mp4abc" contains "mp4"

def test_invalid_numeric_filter():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter("width < abc")

def test_invalid_numeric_filter_with_question_mark():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("width < ? 100")
    format_info = Mock(get=lambda k: 50 if k == 'width' else None)
    result = filter_func(format_info)
