import pytest
import operator
import re
import youtube_dl
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import Mock, patch

class TestYoutubeDLFormatFilter:
    def test_numeric_filter_width_less_than(self):
        ydl = YoutubeDL()
        filter_func = ydl._build_format_filter("width < 100")
        # Assuming formats are available, but for testing, we can mock them
        assert filter_func is not None

    def test_numeric_filter_width_less_equal(self):
        ydl = YoutubeDL()
        filter_func = ydl._build_format_filter("width <= 100")
        assert filter_func is not None

    def test_numeric_filter_width_greater_than(self):
        ydl = YoutubeDL()
        filter_func = ydl._build_format_filter("width > 100")
        assert filter_func is not None

    def test_string_filter_ext_equal(self):
        ydl = YoutubeDL()
        filter_func = ydl._build_format_filter("ext=mp4")
        class MockFormat:
            def __init__(self):
                self._data = {'ext': 'mp4'}
            def get(self, key):
                return self._data.get(key)
        fmt = MockFormat()
        result = filter_func(fmt)
        assert result is True

    def test_string_filter_ext_not_equal(self):
        ydl = YoutubeDL()
        filter_func = ydl._build_format_filter("ext!=mp4")
        class MockFormat:
            def __init__(self):
                self._data = {'ext': 'mp3'}
            def get(self, key):
                return self._data.get(key)
        fmt = MockFormat()
        result = filter_func(fmt)
        assert result is True

    def test_string_filter_ext_startswith(self):
        ydl = YoutubeDL()
        filter_func = ydl._build_format_filter("ext^=mp4")
        class MockFormat:
            def __init__(self):
                self._data = {'ext': 'mp4a'}
            def get(self, key):
                return self._data.get(key)
        fmt = MockFormat()
        result = filter_func(fmt)
        assert result is True

    def test_string_filter_ext_endswith(self):
        ydl =YoutubeDL()
        filter_func = ydl._build_format_filter("ext$=mp4")
        class MockFormat:
            def __init__(self):
                self._data = {'ext': 'abc123mp4'}
            def get(self, key):
                return self._data.get(key)
        fmt = MockFormat()
        result = filter_func(fmt)
        assert result is True


    def test_invalid_filter_spec(self):
        ydl = YoutubeDL()
        with pytest.raises(ValueError):
            ydl._build_format_filter("invalid")

    def test_numeric_filter_width_with_question_mark(self):
        ydl = YoutubeDL()
        filter_func = ydl._build_format_filter("width < ? 100")
        assert filter_func is not None

    def test_numeric_filter_width_with_kB(self):
        ydl =YoutubeDL()
        filter_func = ydl._build_format_filter("width < 100kB")
        assert filter_func is not None


    def test_numeric_filter_tbr_less_than(self):
        ydl = YoutubeDL()
        filter_func = ydl._build_format_filter("tbr < 30")
        assert filter_func is not None

    def test_numeric_filter_tbr_less_equal(self):
        ydl = YoutubeDL()
        filter_func = ydl._build_format_filter("tbr <= 30")
        assert filter_func is not None

    def test_numeric_filter_tbr_greater_than(self):
        ydl = YoutubeDL()
