import re
import pytest
from youtube_dl.utils import js_to_json
from hypothesis import given, strategies as st

# test_js_to_json_mutant_M1

# test_js_to_json_mutant_M2

# test_js_to_json_mutant_M3
def test_js_to_json_mutant_M3():
    code = '010'
    expected = '8'
    assert js_to_json(code) == expected

# test_js_to_json_mutant_M4
def test_js_to_json_mutant_M4():
    code = '010'
    expected = '8'
    assert js_to_json(code) == expected

# test_js_to_json_mutant_M5
def test_js_to_json_mutant_M5():
    code = '"string"'
    expected = '"string"'
    assert js_to_json(code) == expected
