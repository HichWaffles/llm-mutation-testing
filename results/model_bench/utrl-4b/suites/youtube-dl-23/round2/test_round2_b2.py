import re
import pytest
from youtube_dl.utils import js_to_json

def test_mutant_m12_comma_handling():
    # Original code handles commas in comments or as separators
    # The code ',' is not followed by anything, so it's not matched by the regex, so it's not processed
    # The actual code leaves it as is
    code = ','
    expected = ','
    result = js_to_json(code)
    assert result == expected




def test_mutant_m13_number_decimal():
    # Original code converts decimal numbers to JSON, so '123' is converted to '123'
    code = '123'
    expected = '123'
    result = js_to_json(code)
    assert result == expected

def test_mutant_m13_number_hex_with_colon():
    # Original code converts 0x1a: to "26":, so the code is '0x1a:'
    code = '0x1a:'
    expected = '"26":'
    result = js_to_json(code)
    assert result == expected

def test_mutant_m13_number_hex_without_colon():
    # Original code converts 0x1a to 26
    code = '0x1a'
    expected = '26'
    result = js_to_json(code)
    assert result == expected

def test_mutant_m13_string_quotes():
    # Original code checks first character for quotes, so "abc" is processed as string
    # The code is '"abc"', and the actual code may not process it correctly
    code = '"abc"'
    expected = '"abc"'
    result = js_to_json(code)
    assert result == expected

def test_mutant_m13_string_with_escape():
    # Original code handles escaped characters in strings, so '"\\n"' is processed as '"\\n"'
    code = '"\\n"'
    expected = '"\\n"'
    result = js_to_json(code)
    assert result == expected

def test_mutant_m13_string_with_hex():
    # Original code processes hex numbers, so '0x1a' is converted to '26'
    code = '0x1a'
    expected = '26'
    result = js_to_json(code)
    assert result == expected

def test_mutant_m11_hex_number():
    # Original code correctly parses hex numbers like 0x1a
    # The code is '0x1a', and the actual code converts it to '26'
    code = '0x1a'
    expected = '26'
    result = js_to_json(code)
    assert result == expected
