import pytest
import operator
import re
import youtube_dl
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import Mock, patch

def test_string_operator_ext_equals():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("ext=mp4")
    # Test with a format that has ext "mp4"
    format_info = {"ext": "mp4"}
    assert filter_func(format_info) is True
    # Test with a format that has ext "avi"
    format_info = {"ext": "avi"}
    assert filter_func(format_info) is False

def test_string_operator_ext_not_equals():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("ext!=mp4")
    # Test with a format that has ext "mp4"
    format_info = {"ext": "mp4"}
    assert filter_func(format_info) is False
    # Test with a format that has ext "avi"
    format_info = {"ext": "avi"}
    assert filter_func(format_info) is True

def test_string_operator_acodec_equals():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("acodec=mp3")
    # Test with a format that has acodec "mp3"
    format_info = {"acodec": "mp3"}
    assert filter_func(format_info) is True
    # Test with a format that has acodeity "aac"
    format_info = {"acodec": "aac"}
    assert filter_func(format_info) is False

def test_string_operator_acodec_not_equals():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("acodec!=mp3")
    # Test with a format that has acodec "mp3"
    format_info = {"acodec": "mp3"}
    assert filter_func(format_info) is False
    # Test with a format that has acodec "aac"
    format_info = {"acodec": "aac"}
    assert filter_func(format_info) is True

def test_string_operator_vcodec_equals():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("vcodec=av1")
    # Test with a format that has vcodec "av1"
    format_info = {"vcodec": "av1"}
    assert filter_func(format_info) is True
    # Test with a format that has vcodec "h264"
    format_info = {"vcodec": "h264"}
    assert filter_func(format_info) is False

def test_string_operator_vcodec_not_equals():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("vcodec!=av1")
    # Test with a format that has vcodec "av1"
    format_info = {"vcodec": "av1"}
    assert filter_func(format_info) is False
    # Test with a format that has vcodec "h264"
    format_info = {"vcodec": "h264"}
    assert filter_func(format_info) is True

def test_string_operator_container_equals():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("container=mp4")
    # Test with a format that has container "mp4"
    format_info = {"container": "mp4"}
    assert filter_func(format_info) is True
    # Test with a format that has container "avi"
    format_info = {"container": "avi"}
    assert filter_func(format_info) is False

def test_string_operator_container_not_equals():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("container!=mp4")
    # Test with a format that has container "mp4"
    format_info = {"container": "mp4"}
    assert filter_func(format_info) is False
    # Test with a format that has container "avi"
    format_info = {"container": "avi"}
    assert filter_func(format_info) is True

def test_string_operator_protocol_equals():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("protocol=rtmp")
    # Test with a format that has protocol "rtmp"
    format_info = {"protocol": "rtmp"}
    assert filter_func(format_info) is True
    # Test with a format that has protocol "http"
    format_info = {"protocol": "http"}
    assert filter_func(format_info) is False

def test_string_operator_protocol_not_equals():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("protocol!=rtmp")
    # Test with a format that has protocol "rtmp"
    format_info = {"protocol": "rtmp"}
    assert filter_func(format_info) is False
    # Test with a format that has protocol "http"
    format_info = {"protocol": "http"}
    assert filter_func(format_info) is True

def test_string_operator_format_id_equals():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("format_id=123")
    # Test with a format that has format_id "123"
    format_info = {"format_id": "123"}
    assert filter_func(format_info) is True
    # Test with a format that has format_id "456"
    format_info = {"format_id": "456"}
    assert filter_func(format_info) is False

def test_string_operator_format_id_not_equals():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("format_id!=123")
    # Test with a format that has format_id "123"
    format_info = {"format_id": "123"}
    assert filter_func(format_info) is False
    # Test with a format that has format_id "456"
    format_info = {"format_id": "456"}
    assert filter_func(format_info) is True

def test_string_operator_key_not_found():
    ydl = YoutubeDL()
    with pytest.raises(ValueError):
        ydl._build_format_filter("key=abc")


