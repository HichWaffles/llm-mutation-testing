import re
from youtube_dl.utils import js_to_json

# Test cases for js_to_json function


def test_js_to_json_single_quoted_string():
    code = "{'key': 'value'}"
    expected = '{"key": "value"}'
    assert js_to_json(code) == expected




def test_js_to_json_empty_string():
    code = '{}'
    expected = '{}'
    assert js_to_json(code) == expected

def test_js_to_json_empty_array():
    code = '[]'
    expected = '[]'
    assert js_to_json(code) == expected


def test_js_to_json_missing_quotes():
    code = '{key: value}'
    expected = '{"key": "value"}'
    assert js_to_json(code) == expected

def test_js_to_json_extra_comma():
    code = '{"key": "value",}'
    expected = '{"key": "value"}'
    assert js_to_json(code) == expected


# Mutant M11: '\\\\': 'XX\\\\XX'

# Mutant M12: '\\\\': 'XX\\\\XX'

# Mutant M13: "XX\\'XX": "'"
def test_js_to_json_mutant_M13():
    code = "{'key': 'value'}"
    expected = '{"key": "value"}'
    assert js_to_json(code) == expected  # This test should fail for M13

# Mutant M14: "\\'": "XX'XX"
def test_js_to_json_mutant_M14():
    code = "{'key': 'value'}"
    expected = '{"key": "value"}'
    assert js_to_json(code) == expected  # This test should fail for M14

# Mutant M15: 'XX"XX': '\\"'

# Mutant M16: '"': 'XX\\"XX'

# Mutant M17: }[m.group(None)], v)

# Mutant M18: }[m.group(1)], v)

# Mutant M19: XX,(\s*[\]}])XX

# Mutant M20: ,(\s*[\]}]) -> None
