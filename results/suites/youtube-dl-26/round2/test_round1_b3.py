import re
import pytest
from youtube_dl.utils import js_to_json

# Test normal JSON conversion
def test_js_to_json_normal():
    assert js_to_json('"test"') == '"test"'
    assert js_to_json("'test'") == '"test"'
    assert js_to_json('true') == 'true'
    assert js_to_json('false') == 'false'
    assert js_to_json('null') == 'null'

# Test empty string
def test_js_to_json_empty_string():
    assert js_to_json('') == ''

# Test whitespace

# Test integer conversion

# Test string escaping
def test_js_to_json_string_escaping():
    assert js_to_json('"test\\n"') == '"test\\n"'
    assert js_to_json('"test\\t"') == '"test\\t"'
    assert js_to_json('"test\\b"') == '"test\\b"'
    assert js_to_json('"test\\f"') == '"test\\f"'
    assert js_to_json('"test\\r"') == '"test\\r"'
    assert js_to_json('"test\\u0000"') == '"test\\u0000"'

# Test comment removal

# Test trailing comma removal
def test_js_to_json_trailing_comma_removal():
    assert js_to_json('{"key": "value",}') == '{"key": "value"}'

# Test function name matching

# Test boundary value for integer conversion

# Test invalid JSON

# Test mutant M21

# Test mutant M22

# Test mutant M23

# Test mutant M24

# Test mutant M25

# Test mutant M26

# Test mutant M27

# Test mutant M28

# Test mutant M29

# Test mutant M30
