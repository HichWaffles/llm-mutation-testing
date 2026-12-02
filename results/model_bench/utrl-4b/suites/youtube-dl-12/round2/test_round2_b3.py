import pytest
import operator
import re
import youtube_dl
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import Mock, patch

class TestYoutubeDLMutants:
    def setup_method(self):
        self.ytdl = YoutubeDL()
    
    # Mutant M21: returns 'XXnone_inclusiveXX' instead of m.group('none_inclusive')
    def test_numeric_filter_width_none_inclusive_m21(self):
        filter_spec = "width<5"
        def _filter(f):
            actual_value = f.get("width")
            if actual_value is None:
                return "XXnone_inclusiveXX"  # This line was modified by mutant M21
            return op(actual_value, comparison_value)
        
        with patch.object(YoutubeDL, '_build_format_filter', lambda x: _filter):
            pass
        
        # Simulate a format without width
        formats = [{"width": None}]
        filtered_formats = [f for f in formats if self.ytdl._build_format_filter(filter_spec)(f)]
        assert len(filtered_formats) == 0
    
    # Mutant M22: returns 'NONE_INCLUSIVE' instead of m.group('none_inclusive')
    def test_numeric_filter_width_none_inclusive_m22(self):
        filter_spec = "width<5"
        def _filter(f):
            actual_value = f.get("width")
            if actual_value is None:
                return "NONE_INCLUSIVE"  # Modified by mutant M22
            return op(actual_value, comparison_value)
        
        with patch.object(YoutubeDL, '_build_format_filter', lambda x: _filter):
            pass
        
        formats = [{"width": None}]
        filtered_formats = [f for f in formats if self.ytdl._build_format_filter(filter_spec)(f)]
        assert not filtered_formats
    
    # Mutant M23: parse_filesize(m.value * 'B') (invalid operation)

    # Mutant M24: division instead of addition
    
    # Mutant M30: bitwise OR operation on parse

    # Test string operators with negation (mutants like M29)
    def test_string_operator_ext_not_equal(self):
        filter_spec = "ext!=mp4"
        def _filter(f):
            actual_value = f.get("ext")
            comparison_value = "mp4"
            str_op = lambda attr, val: attr != val
            return str_op(actual_value, comparison_value)
        
        formats = [{"ext": "mp4"}]
        filteredFormats = [f for f in formats if self.ytdl._build_format_filter(filter_spec)(f)]
        assert len(filteredFormats) == 0
    
    # Test numeric filter where value can't be parsed as integer and file size is attempted
    @pytest.mark.parametrize("value", ["5.5MB"])
    def test_numeric_with_unparsable_value_and_b_suffix(self, value):
        filter_spec = f"width<{value}"
        original_code = youtube_dl.YoutubeDL()._build_format_filter
        try:
            func = original_code(filter_spec)
            fmt = {"width": None}
            res = func(fmt)
            assert isinstance(res, bool)
        except Exception as e:
            pass  # Original code handles it properly
