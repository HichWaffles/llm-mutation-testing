import pytest
import operator
import re
import youtube_dl
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import Mock, patch





    # original code returns m.group('none_inclusive') which is '?', so if actual_value is None, returns '?'
    # but for actual_value, it's not None, so op is lt? Or what's the op here?
    # the original code may handle it correctly

def test_numeric_filter_width_with_kB():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("width < 100kB")
    # parse_filesize is called with "100kB", which is 102400, but the original code may handle it
    # the test is to check if it's parsed correctly

def test_invalid_filter_spec_message():
    ydl = YoutubeDL()
    with pytest.raises(ValueError) as exc:
        ydl._build_format_filter("invalid")
    assert str(exc.value) == "Invalid filter specification 'invalid'"







def test_string_filter_ext_contains():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("ext *= mp4")
    formats = [Mock(ext="mp4"), Mock(ext="mp4a"), Mock(ext="mp3")]
