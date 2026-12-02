import pytest
import operator
import re
import youtube_dl
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import Mock, patch

def test_numeric_filter_width_less_than():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("width < 1080")
    mock_format = Mock()
    mock_format.get = Mock(return_value=1079)
    assert filter_func(mock_format) is True
    mock_format.get = Mock(return_value=1080)
    assert filter_func(mock_format) is False
    mock_format.get = Mock(return_value=1081)
    assert filter_func(mock_format) is False

def test_numeric_filter_width_less_equal():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("width <= 1080")
    mock_format = Mock()
    mock_format.get = Mock(return_value=1079)
    assert filter_func(mock_format) is True
    mock_format.get = Mock(return_value=1080)
    assert filter_func(mock_format) is True
    mock_format.get = Mock(return_value=1081)
    assert filter_func(mock_format) is False

def test_numeric_filter_width_greater_than():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("width > 1080")
    mock_format = Mock()
    mock_format.get = Mock(return_value=1079)
    assert filter_func(mock_format) is False
    mock_format.get = Mock(return_value=1080)
    assert filter_func(mock_format) is False
    mock_format.get = Mock(return_value=1081)
    assert filter_func(mock_format) is True

def test_numeric_filter_width_greater_equal():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("width >= 1080")
    mock_format = Mock()
    mock_format.get = Mock(return_value=1079)
    assert filter_func(mock_format) is False
    mock_format.get = Mock(return_value=1080)
    assert filter_func(mock_format) is True
    mock_format.get = Mock(return_value=1081)
    assert filter_func(mock_format) is True

def test_numeric_filter_width_equal():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("width = 1080")
    mock_format = Mock()
    mock_format.get = Mock(return_value=1080)
    assert filter_func(mock_format) is True
    mock_format.get = Mock(return_value=1079)
    assert filter_func(mock_format) is False
    mock_format.get = Mock(return_value=1081)
    assert filter_func(mock_format) is False

def test_numeric_filter_width_not_equal():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("width != 1080")
    mock_format = Mock()
    mock_format.get = Mock(return_value=1080)
    assert filter_func(mock_format) is False
    mock_format.get = Mock(return_value=1079)
    assert filter_func(mock_format) is True
    mock_format.get = Mock(return_value=1081)
    assert filter_func(mock_format) is True

def test_string_filter_ext_equal():
    ydl = YoutubeDL()
