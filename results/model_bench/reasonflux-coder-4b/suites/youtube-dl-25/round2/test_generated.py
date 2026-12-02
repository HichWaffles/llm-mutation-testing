import pytest
from youtube_dl.utils import js_to_json


def test_js_true():
    assert js_to_json('true') == 'true'


def test_js_false():
    assert js_to_json('false') == 'false'


def test_js_null():
    assert js_to_json('null') == 'null'


def test_js_string_with_escape_double_quote():
    result = js_to_json('"Hello\\\"World"')
    expected = '"Hello\\"World"'
    assert result == expected




def test_js_number_decimal():
    assert js_to_json('1234567890') == '1234567890'








def test_js_comment_inside_quotes():
    result = js_to_json('"// comment here"')
    expected = '"// comment here"'
    assert result == expected


def test_js_empty_string():
    assert js_to_json('""') == '""'




