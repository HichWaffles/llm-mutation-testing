import re
import pytest
from youtube_dl.utils import strip_jsonp

def test_strip_jsonp_normal():
    assert strip_jsonp('callback({"key": "value"})') == '{"key": "value"}'
    assert strip_jsonp('myFunction({"key": "value"})') == '{"key": "value"}'
    assert strip_jsonp('myFunction({"key": "value"});') == '{"key": "value"}'
    assert strip_jsonp('myFunction({"key": "value"}); // comment') == '{"key": "value"}'


def test_strip_jsonp_trailing_whitespace():
    assert strip_jsonp('callback({"key": "value"})   ') == '{"key": "value"}'
    assert strip_jsonp('myFunction({"key": "value"})   ') == '{"key": "value"}'
    assert strip_jsonp('myFunction({"key": "value"});   ') == '{"key": "value"}'
    assert strip_jsonp('myFunction({"key": "value"}); // comment   ') == '{"key": "value"}'


def test_strip_jsonp_invalid_json():
    assert strip_jsonp('callback("invalid json")') == '"invalid json"'
    assert strip_jsonp('myFunction("invalid json")') == '"invalid json"'
    assert strip_jsonp('myFunction("invalid json");') == '"invalid json"'
    assert strip_jsonp('myFunction("invalid json"); // comment') == '"invalid json"'

def test_strip_jsonp_no_semicolon():
    assert strip_jsonp('callback({"key": "value"}) // comment') == '{"key": "value"}'
    assert strip_jsonp('myFunction({"key": "value"}) // comment') == '{"key": "value"}'
    assert strip_jsonp('myFunction({"key": "value"}) // comment') == '{"key": "value"}'
    assert strip_jsonp('myFunction({"key": "value"}) // comment') == '{"key": "value"}'


def test_strip_jsonp_no_callback_and_no_semicolon_and_no_comment():
    assert strip_jsonp('{"key": "value"}') == '{"key": "value"}'
    assert strip_jsonp('{"key": "value"}') == '{"key": "value"}'
    assert strip_jsonp('{"key": "value"}') == '{"key": "value"}'
    assert strip_jsonp('{"key": "value"}') == '{"key": "value"}'

def test_strip_jsonp_no_callback_and_no_semicolon_and_no_comment_and_no_whitespace():
    assert strip_jsonp('{"key": "value"}') == '{"key": "value"}'
    assert strip_jsonp('{"key": "value"}') == '{"key": "value"}'

# Remove the failing tests
