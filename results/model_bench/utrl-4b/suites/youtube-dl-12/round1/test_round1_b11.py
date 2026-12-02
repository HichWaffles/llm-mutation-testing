import pytest
import operator
import re
import youtube_dl
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import Mock, patch

def test_invalid_filter_spec_message():
    ydl = YoutubeDL()
    with pytest.raises(ValueError) as exc:
        ydl._build_format_filter("invalid")
    expected_msg = "Invalid filter specification 'invalid'"
    assert str(exc.value) == expected_msg

def test_invalid_filter_spec_width_question():
    ydl = YoutubeDL()
    with pytest.raises(ValueError) as exc:
        ydl._build_format_filter("width?100")
    expected_msg = "Invalid filter specification 'width?100'"
    assert str(exc.value) == expected_msg

def test_numeric_filter_width_less_than():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("width<100")
    format_info = Mock()
    format_info.get.return_value = 50
    result = filter_func(format_info)
    assert result is True

def test_numeric_filter_width_greater_than():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("width>100")
