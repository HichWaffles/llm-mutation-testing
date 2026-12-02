import pytest
import operator
import re
import youtube_dl
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import Mock, patch

def test_string_filter_ext_startswith():
    filter_spec = "ext^=mp4"
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter(filter_spec)
    # Create a format object with ext='mp4'
    format_obj = Mock()
    format_obj.get.return_value = 'mp4'
    result = filter_func(format_obj)
    assert result is True

def test_string_filter_ext_endswith():
    filter_spec = "ext$=mp4"
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter(filter_spec)
    # Create a format object with ext='mp4'
    format_obj = Mock()
    format_obj.get.return_value = 'mp4'
    result = filter_func(format_obj)
    assert result is True

def test_string_filter_ext_contains():
    filter_spec = "ext*=mp4"
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter(filter_spec)
    # Create a format object with ext='mp4'
    format_obj = Mock()
    format_obj.get.return_value = 'mp4'
    result = filter_func(format_obj)
    assert result is True

def test_string_filter_ext_notstartswith():
    filter_spec = "ext!^=mp4"
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter(filter_spec)
