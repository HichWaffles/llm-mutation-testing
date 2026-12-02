import pytest
import operator
import re
import youtube_dl
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import Mock, patch

def test_numeric_filter_width_less_than():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("width < 100")
    # Mock a format with width 90
    format_mock = Mock()
    format_mock.get.return_value = 90
    result = filter_func(format_mock)
    assert result  # 90 < 100 is True

def test_numeric_filter_width_less_than_with_kB():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("width < 100kB")
    # Mock a format with width 90
    format_mock = Mock()
    format_mock.get.return_value = 90
    result = filter_func(format_mock)
    assert result  # 90 < 100kB (converted to 102400) is True

def test_numeric_filter_width_less_than_with_question_mark():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter("width < 100?")

def test_numeric_filter_width_less_equal():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("width <= 100")
    # Mock a format with width 90
    format_mock = Mock()
    format_mock.get.return_value = 90
    result = filter_func(format_mock)
    assert result  # 90 <= 100 is True

def test_numeric_filter_width_greater_than():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("width > 100")
    # Mock a format with width 100
    format_mock = Mock()
    format_mock.get.return_value = 100
    result = filter_func(format_mock)
    assert not result  # 100 > 100 is False

def test_numeric_filter_width_greater_equal():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("width >= 100")
    # Mock a format with width 100
    format_mock = Mock()
    format_mock.get.return_value = 100
    result = filter_func(format_mock)
    assert result  # 100 >= 100 is True

