import pytest
import re
from youtube_dl.utils import ExtractorError, js_to_json, UnavailableVideoError


def test_extractor_error_init_with_tb():
    try:
        raise ValueError("test error")
    except ValueError as e:
        with pytest.raises(ExtractorError) as exc_info:
            raise ExtractorError("test error", tb=e.__traceback__)
    assert exc_info.value.traceback is not None


def test_extractor_error_init_with_cause():
    with pytest.raises(ExtractorError) as exc_info:
        raise ExtractorError("test error", cause="test cause")
    assert exc_info.value.cause == "test cause"


def test_js_to_json():
    code = '{"key": "value"}'
    assert js_to_json(code) == '{"key": "value"}'

def test_js_to_json_with_single_quoted_key():
    code = "{'key': 'value'}"
    assert js_to_json(code) == '{"key": "value"}'

def test_js_to_json_with_single_quoted_value():
    code = '{"key": \'value\'}'
    assert js_to_json(code) == '{"key": "value"}'

def test_js_to_json_with_mixed_quotes():
    code = "{'key': 'value'}"
    assert js_to_json(code) == '{"key": "value"}'


def test_js_to_json_with_extra_quotes():
    code = "{'key': 'value'}"
    assert js_to_json(code) == '{"key": "value"}'

def test_js_to_json_with_invalid_value():
    code = '{"key": 123}'
    assert js_to_json(code) == '{"key": 123}'

def test_js_to_json_with_true_value():
    code = '{"key": true}'
    assert js_to_json(code) == '{"key": true}'

def test_js_to_json_with_false_value():
    code = '{"key": false}'
    assert js_to_json(code) == '{"key": false}'

def test_js_to_json_with_nested_object():
    code = '{"key": {"subkey": "value"}}'
    assert js_to_json(code) == '{"key": {"subkey": "value"}}'

def test_js_to_json_with_array():
    code = '{"key": ["value1", "value2"]}'
    assert js_to_json(code) == '{"key": ["value1", "value2"]}'

def test_js_to_json_with_empty_string():
    code = '{"key": ""}'
    assert js_to_json(code) == '{"key": ""}'

def test_js_to_json_with_null():
    code = '{"key": null}'
    assert js_to_json(code) == '{"key": null}'

