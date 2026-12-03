import re
from youtube_dl.utils import js_to_json

# Test for mutant M11
def test_js_to_json_mutant_M11():
    code = '{"key": "value"}'
    expected = '{"key": "value"}'
    assert js_to_json(code) == expected

# Test for mutant M12
def test_js_to_json_mutant_M12():
    code = '{"key": "value"}'
    expected = '{"key": "value"}'
    assert js_to_json(code) == expected

# Test for mutant M13
def test_js_to_json_mutant_M13():
    code = '{"key": "value"}'
    expected = '{"key": "value"}'
    assert js_to_json(code) == expected

# Test for mutant M14
def test_js_to_json_mutant_M14():
    code = '{"key": "value"}'
    expected = '{"key": "value"}'
    assert js_to_json(code) == expected
