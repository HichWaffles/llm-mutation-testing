import pytest
import operator
import re
from youtube_dl.YoutubeDL import YoutubeDL

def parse_filesize(value):
    # Mock implementation of parse_filesize for testing purposes
    return int(value)

class TestYoutubeDL:
    @pytest.fixture
    def ydl(self):
        return YoutubeDL()






    def test_build_format_filter_invalid(self, ydl):
        with pytest.raises(ValueError):
            ydl._build_format_filter("tbr>abc")

    def test_build_format_filter_invalid_operator(self, ydl):
        with pytest.raises(ValueError):
            ydl._build_format_filter("tbr@500")

    def test_build_format_filter_invalid_key(self, ydl):
        with pytest.raises(ValueError):
            ydl._build_format_filter("invalid_key>500")

    def test_build_format_filter_invalid_value(self, ydl):
        with pytest.raises(ValueError):
            ydl._build_format_filter("tbr=abc")







