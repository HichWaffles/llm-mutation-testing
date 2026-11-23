import json
import re

import pytest

from youtube_dl.utils import js_to_json


def test_simple_identifier_key():
    code = "{foo:1,bar:true}"
    expected = '{"foo":1,"bar":true}'
    assert js_to_json(code) == expected


def test_identifier_with_dot():
    code = "{foo.bar:2}"
    expected = '{"foo.bar":2}'
    assert js_to_json(code) == expected


def test_true_false_null_keys():
    # true/false/null are treated as literals, not quoted
    code = "{true:1,false:2,null:3}"
    expected = "{true:1,false:2,null:3}"
    assert js_to_json(code) == expected


def test_double_quoted_string_escaped_single_quote():
    # escaped single quote inside double‑quoted string should become a plain single quote
    code = '{"msg":"It\\\'s ok"}'
    expected = '{"msg":"It\'s ok"}'
    assert js_to_json(code) == expected


def test_single_quoted_string_escapes():
    # backslashes, escaped single quotes and double quotes are handled correctly
    code = "{msg:'a\\\\b\\'c\"d'}"
    # Expected inner value after processing: a\\b'c\"d
    expected = '{"msg":"a\\\\b\'c\\\"d"}'
    assert js_to_json(code) == expected


def test_remove_trailing_comma_array():
    code = "[1,2,]"
    expected = "[1,2]"
    assert js_to_json(code) == expected


def test_remove_trailing_comma_object():
    code = "{a:1,b:2,}"
    expected = '{"a":1,"b":2}'
    assert js_to_json(code) == expected


def test_nested_structure_and_commas():
    code = "{a:{b:['c',],},}"
    expected = '{"a":{"b":["c"]}}'
    assert js_to_json(code) == expected


def test_identifier_underscore_and_numbers():
    code = "{_var123:42}"
    expected = '{"_var123":42}'
    assert js_to_json(code) == expected


def test_no_change_on_valid_json():
    # Already valid JSON should stay unchanged (except possible removal of trailing commas)
    code = '{"x":10,"y":[true,false,null],"z":{"inner":"value"}}'
    expected = code  # no trailing commas in this string
    assert js_to_json(code) == expected
