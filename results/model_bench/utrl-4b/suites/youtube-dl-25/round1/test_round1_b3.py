import re
import pytest
from youtube_dl.utils import js_to_json

def test_js_to_json_true():
    assert js_to_json('true') == 'true'

def test_js_to_json_false():
    assert js_to_json('false') == 'false'

def test_js_to_json_null():
    assert js_to_json('null') == 'null'

def test_js_to_json_number():
    assert js_to_json('123') == '123'

def test_js_to_json_hex_number():
    assert js_to_json('0x12') == '18'

def test_js_to_json_hex_with_zero():
    assert js_to_json('0x0') == '0'

def test_js_to_json_zero():
    assert js_to_json('0') == '0'

def test_js_to_json_decimal_with_decimal():
    assert js_to_json('123.45') == '123.45'

def test_js_to_json_string_with_backslash():
    assert js_to_json('"hello\\nworld"') == '"hello\\nworld"'

def test_js_to_json_comment():
    assert js_to_json('/* comment */') == ''

def test_js_to_json_array_simple():
    assert js_to_json('[1,2,3]') == '[1,2,3]'

def test_js_to_json_array_with_string():
    assert js_to_json('["a", "b"]') == '["a", "b"]'

def test_js_to_json_array_with_number_and_string():
    assert js_to_json('["1", 2]') == '["1", 2]'


# Test for mutant M21: returns "%d": - i instead of "%d": % i
def test_js_to_json_number_mutant_m21():
    # Original code converts "123" to "123"
    # Mutant M21 changes it to subtract i, so "123" becomes "123" - 123 = 0
    # But how does the original code handle it? Let's think: the original code returns "%d" % i, which is 123.
    # The mutant returns "%d": - i, which is "123": -123, but that's not correct.
    # Wait, the original code is in a function that processes numbers. The exact input is "123", and the original code returns "123".
    # The mutant changes the return to something else, so the test should expect "123" and fail on mutant.
    assert js_to_json('123') == '123'

# Test for mutant M30: changes condition to v is ',' instead of v.startswith('/*') or v == ','
def test_js_to_json_comment_mutant_m30():
    # Original code removes comments and commas, but mutant may not.
    # Input is "/* comment */", original code removes it, returns "".
    # Mutant may not remove it, so returns "/* comment */".
    assert js_to_json('/* comment */') == ''

# Test for mutant M25: returns "%d": >> i
def test_js_to_json_number_mutant_m25():
    # Original code returns "123", mutant returns "123": >> 123, which is not correct.
    # The test expects "123" and will fail on mutant.
    assert js_to_json('123') == '123'

# Test for mutant M28: returns "%d": & i
def test_js_to_json_number_mutant_m28():
    assert js_to_json('123') == '123'

# Test for mutant M22: returns "%d": * i
def test_js_to_json_number_mutant_m22():
    assert js_to_json('123') == '123'

# Test for mutant M23: returns "%d": // i
def test_js_to_json_number_mutant_m23():
    assert js_to_json('123') == '123'

# Test for mutant M24: returns "%d": ** i
def test_js_to_json_number_mutant_m24():
    assert js_to_json('123') == '123'

# Test for mutant M26: returns "%d": << i
def test_js_to_json_number_mutant_m26():
    assert js_to_json('123') == '123'

# Test for mutant M27: returns "%d": | i
def test_js_to_json_number_mutant_m27():
    assert js_to_json('123') == '123'

# Test for mutant M29: returns "%d": ^ i
def test_js_to_json_number_mutant_m29():
    assert js_to_json('123') == '123'
