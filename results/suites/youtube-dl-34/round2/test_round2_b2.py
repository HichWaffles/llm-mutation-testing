import pytest
import re
from youtube_dl.utils import ExtractorError, js_to_json, UnavailableVideoError


def test_js_to_json_remove_trailing_comma_with_array():
    code = '[1, 2,]'
    expected = '[1, 2]'
    assert js_to_json(code) == expected


def test_js_to_json_remove_trailing_comma_with_empty_array():
    code = '[]'
    expected = '[]'
    assert js_to_json(code) == expected

def test_js_to_json_remove_trailing_comma_with_empty_object():
    code = '{}'
    expected = '{}'
    assert js_to_json(code) == expected









def test_js_to_json_remove_trailing_comma_with_array():
    code = '[1, 2, 3,]'
    expected = '[1, 2, 3]'
    assert js_to_json(code) == expected

def test_js_to_json_remove_trailing_comma_with_empty_string():
    code = '{"a": ""}'
    expected = '{"a": ""}'
    assert js_to_json(code) == expected

def test_js_to_json_remove_trailing_comma_with_null():
    code = '{"a": null}'
    expected = '{"a": null}'
    assert js_to_json(code) == expected




def test_js_to_json_remove_trailing_comma_with_arrays():
    code = '[1, [2, 3,],]'
    expected = '[1, [2, 3]]'
    assert js_to_json(code) == expected










def test_js_to_json_remove_trailing_comma_with_nested_array():
    code = '[1, [2, 3,],]'
    expected = '[1, [2, 3]]'
    assert js_to_json(code) == expected



def test_js_to_json_remove_trailing_comma_with_null():
    code = '{"a": null,}'
    expected = '{"a": null}'
    assert js_to_json(code) == expected



def test_js_to_json_remove_trailing_comma_with_empty_object():
    code = '{}'
    expected = '{}'
    assert js_to_json(code) == expected

def test_js_to_json_remove_trailing_comma_with_empty_array():
    code = '[]'
    expected = '[]'
    assert js_to_json(code) == expected









def test_js_to_json_remove_trailing_comma_with_array():
    code = '[1, 2, 3,]'
    expected = '[1, 2, 3]'
    assert js_to_json(code) == expected

def test_js_to_json_remove_trailing_comma_with_empty_string():
    code = '{"a": ""}'
    expected = '{"a": ""}'
    assert js_to_json(code) == expected

def test_js_to_json_remove_trailing_comma_with_null():
    code = '{"a": null}'
    expected = '{"a": null}'
    assert js_to_json(code) == expected




def test_js_to_json_remove_trailing_comma_with_arrays():
    code = '[1, [2, 3,],]'
    expected = '[1, [2, 3]]'
    assert js_to_json(code) == expected
