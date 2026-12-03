import pytest
import operator
import re
from youtube_dl.YoutubeDL import YoutubeDL

def test_build_format_filter_invalid_operator():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter("width<")

def test_build_format_filter_invalid_key():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter("invalid_key=100")

def test_build_format_filter_invalid_value():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter("width=abc")



def test_build_format_filter_str_negation():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("ext!=mp4")
    assert filter_func({"ext": "mp4"}) is False
    assert filter_func({"ext": "avi"}) is True


def test_build_format_filter_str_negation_str():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("ext!=mp4")
    assert filter_func({"ext": "mp4"}) is False
    assert filter_func({"ext": "avi"}) is True


def test_build_format_filter_str_negation_str_str():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("ext!=mp4")
    assert filter_func({"ext": "mp4"}) is False
    assert filter_func({"ext": "avi"}) is True

