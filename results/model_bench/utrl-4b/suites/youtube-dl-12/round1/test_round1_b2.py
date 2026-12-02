import pytest
import operator
import re
import youtube_dl
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import Mock, patch

def test_numeric_filter_width_less_than():
    # Arrange
    ydl =YoutubeDL()
    filter_func = ydl._build_format_filter("width<1080")
    # Act
    format_dict = {'width': 1079}
    result = filter_func(format_dict)
    # Assert
    assert result is True

def test_numeric_filter_width_less_equal():
    # Arrange
    ydl =YoutubeDL()
    filter_func = ydl._build_format_filter("width<=1080")
    # Act
    format_dict = {'width': 1080}
    result = filter_func(format_dict)
    # Assert
    assert result is True

def test_numeric_filter_width_greater_than():
    # Arrange
    ydl =YoutubeDL()
    filter_func = ydl._build_format_filter("width>1080")
    # Act
    format_dict = {'width': 1081}
    result = filter_func(format_dict)
    # Assert
    assert result is True

def test_numeric_filter_width_greater_equal():
    # Arrange
    ydl =YoutubeDL()
    filter_func = ydl._build_format_filter("width>=1080")
    # Act
    format_dict = {'width': 1080}
    result = filter_func(format_dict)
    # Assert
    assert result is True

def test_numeric_filter_width_equal():
    # Arrange
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("width=1080")
    # Act
    format_dict = {'width': 1080}
    result = filter_func(format_dict)
    # Assert
    assert result is True

def test_numeric_filter_width_not_equal():
    # Arrange
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("width!=1080")
    # Act
    format_dict = {'width': 1079}
    result = filter_func(format_dict)
    # Assert
    assert result is True

def test_numeric_filter_width_not_equal_with_1080():
    # Arrange
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("width!=1080")
    # Act
    format_dict = {'width': 1080}
    result = filter_func(format_dict)
    # Assert
    assert result is False

def test_string_filter_ext_equal():
    # Arrange
    ydl =YoutubeDL()
    filter_func = ydl._build_format_filter("ext=mp4")
    # Act
    format_dict = {'ext': 'mp4'}
    result = filter_func(format_dict)
    # Assert
    assert result is True


def test_string_filter_ext_equal_with_other_value():
    # Arrange
    ydl =YoutubeDL()
    filter_func = ydl._build_format_filter("ext=mp4")
    # Act
    format_dict = {'ext': 'avi'}
    result = filter_func(format_dict)
    # Assert
    assert result is False

def test_string_filter_ext_startswith():
    # Arrange
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("ext^=mp4")
    # Act
    format_dict = {'ext': 'mp4'}
    result = filter_func(format_dict)
    # Assert
    assert result is True

def test_string_filter_ext_startswith_with_other():
    # Arrange
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("ext^=mp4")
    # Act
