import re
import pytest
from youtube_dl.utils import js_to_json

def test_js_to_json_true():
    assert js_to_json("true") == "true"

def test_js_to_json_false():
    assert js_to_json("false") == "false"

def test_js_to_json_null():
    assert js_to_json("null") == "null"

def test_js_to_json_number():
    assert js_to_json("123") == "123"

def test_js_to_json_hex_number():
    assert js_to_json("0x1a") == "26"




def test_js_to_json_hex_with_zero():
    assert js_to_json("0x0") == "0"

def test_js_to_json_zero():
    assert js_to_json("0") == "0"

def test_js_to_json_decimal_with_decimal():
    assert js_to_json("123.45") == "123.45"






def test_js_to_json_string_with_backslash():
    assert js_to_json('"Hello\\nWorld"') == '"Hello\\nWorld"'



def test_js_to_json_comment():
    assert js_to_json("/* comment */") == ""





def test_js_to_json_array_simple():
    assert js_to_json("[1, 2, 3]") == "[1, 2, 3]"

def test_js_to_json_array_with_string():
    assert js_to_json("[\"Hello\"]") == '["Hello"]'

def test_js_to_json_array_with_number_and_string():
    assert js_to_json("[1, \"Hello\"]") == '[1, "Hello"]'

def test_js_to_json_array_with_comment():
    assert js_to_json("[1/* comment */2]") == "[12]"

