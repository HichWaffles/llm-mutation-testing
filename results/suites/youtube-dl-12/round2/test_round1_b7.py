import pytest
from youtube_dl.YoutubeDL import YoutubeDL
import operator

def test_build_format_filter_invalid_operator():
    with pytest.raises(ValueError):
        YoutubeDL()._build_format_filter("width<")

def test_build_format_filter_invalid_key():
    with pytest.raises(ValueError):
        YoutubeDL()._build_format_filter("invalid_key==100")

def test_build_format_filter_invalid_value():
    with pytest.raises(ValueError):
        YoutubeDL()._build_format_filter("width=abc")

def test_build_format_filter_str_eq():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("ext=mp4")
    assert filter_func({"ext": "mp4"}) is True
    assert filter_func({"ext": "avi"}) is False

def test_build_format_filter_str_neq():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("ext!=mp4")
    assert filter_func({"ext": "mp4"}) is False
    assert filter_func({"ext": "avi"}) is True



