import pytest
import operator
import re
import youtube_dl
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import Mock, patch

def test_invalid_filter_spec():
    ydl = YoutubeDL()
    with pytest.raises(ValueError, match="Invalid filter specification 'invalid_filter'"):
        ydl._build_format_filter("invalid_filter")

def test_numeric_filter_width_less_than():
    ydl = YoutubeDL()
    filter_spec = "width < 1080"
    filter_func = ydl._build_format_filter(filter_spec)
    # Assuming formats are available, but for testing, we can mock them
    # For example, a format with width 1080
    format1 = {"width": 1080}
    result = filter_func(format1)
    # The filter is "width < 1080", so 1080 is not less than 1080, so it should return False
    assert not result

def test_numeric_filter_width_less_equal():
    ydl = YoutubeDL()
    filter_spec = "width <= 1080"
    filter_func = ydl._build_format_filter(filter_spec)
    format1 = {"width": 1080}
    result = filter_func(format1)
    # 1080 <= 1080 is True
    assert result

def test_numeric_filter_width_greater_than():
    ydl = YoutubeDL()
    filter_spec = "width > 1080"
    filter_func = ydl._build_format_filter(filter_spec)
    format1 = {"width": 1080}
    result = filter_func(format1)
    # 1080 > 1080 is False
    assert not result

def test_numeric_filter_width_greater_equal():
    ydl = YoutubeDL()
    filter_spec = "width >= 1080"
    filter_func = ydl._build_format_filter(filter_spec)
    format1 = {"width": 1080}
    result = filter_func(format1)
    # 1080 >= 1080 is True
    assert result

def test_numeric_filter_width_equal():
    ydl = YoutubeDL()
    filter_spec = "width = 1080"
    filter_func = ydl._build_format_filter(filter_spec)
    format1 = {"width": 1080}
    result = filter_func(format1)
    # 1080 == 1080 is True
    assert result

def test_numeric_filter_width_not_equal():
    ydl = YoutubeDL()
    filter_spec = "width != 1080"
    filter_func = ydl._build_format_filter(filter_spec)
    format1 = {"width": 1080}
    result = filter_func(format1)
    # 1080 != 1080 is False
    assert not result

def test_string_operator_ext_equal():
    ydl = YoutubeDL()
    filter_spec = "ext = mp4"
    filter_func = ydl._build_format_filter(filter_spec)
    format1 = {"ext": "mp4"}
    result = filter_func(format1)
    # "mp4" == "mp4" is True
    assert result

def test_string_operator_ext_not_equal():
    ydl = YoutubeDL()
    filter_spec = "ext != mp4"
    filter_func = ydl._build_format_filter(filter_spec)
    format1 = {"ext": "mp4"}
    result = filter_func(format1)
    # "mp4" != "mp4" is False
    assert not result

def test_string_operator_ext_startswith():
    ydl = YoutubeDL()
    filter_spec = "ext ^= mp4"
    filter_func = ydl._build_format_filter(filter_spec)
    format1 = {"ext": "mp4"}
    result = filter_func(format1)
    # "mp4".startswith("mp4") is True
    assert result

def test_string_operator_ext_startswith_with_other():
    ydl = YoutubeDL()
    filter_spec = "ext ^= mp"
    filter_func = ydl._build_format_filter(filter_spec)
    format1 = {"ext": "mp4"}
    result = filter_func(format1)
    # "mp4".startswith("mp") is True
    assert result

def test_string_operator_ext_endswith():
    ydl = YoutubeDL()
    filter_spec = "ext $= mp4"
    filter_func = ydl._build_format_filter(filter_spec)
    format1 = {"ext": "mp4"}
    result = filter_func(format1)
    # "mp4".endswith("mp4") is True
    assert result

def test_string_operator_ext_contains():
    ydl = YoutubeDL()
    filter_spec = "ext *=" "mp4"
    filter_func = ydl._build_format_filter(filter_spec)
    format1 = {"ext": "mp4"}
    result = filter_func(format1)
    # "mp4" in "mp4" is True
    assert result



