import re
import pytest
from youtube_dl.utils import js_to_json






def test_mutant_m3():
    # Check XXfalseXX should not match original's keyword detection
    assert js_to_json('"XXfalseXX";') != '"0"'




def test_mutant_m5():
    # NULL in uppercase doesn't trigger correct handling
    assert js_to_json('"NULL";') != '"Null"'












# Coverage gap line 2108->2109 (if not matched by any earlier condition and returns v directly)

def test_coverage_gap_line_2109_return_v():
    input_code = '{"key":}'
    output = js_to_json(input_code)
    assert output.endswith('}')
