import pytest
import re
from youtube_dl.utils import ExtractorError, js_to_json, UnavailableVideoError

def test_extractor_error_init_with_cause():
    cause = ValueError("Invalid value")
    error = ExtractorError("Test error", cause=cause)
    assert error.cause is cause

def test_extractor_error_init_with_video_id():
    error = ExtractorError("Test error", video_id="abc123")
    assert error.video_id == "abc123"


def test_extractor_error_init_with_traceback():
    tb = "Traceback object"
    error = ExtractorError("Test error", tb=tb)
    assert error.traceback == tb

def test_js_to_json_with_valid_json():
    code = '{"key": "value"}'
    result = js_to_json(code)
    assert result == '{"key": "value"}'


def test_js_to_json_with_missing_quotes():
    code = '{key: "value"}'
    result = js_to_json(code)
    assert result == '{"key": "value"}'

def test_js_to_json_with_nested_objects():
    code = '{"key": {"subkey": "subvalue"}}'
    result = js_to_json(code)
    assert result == '{"key": {"subkey": "subvalue"}}'

def test_js_to_json_with_arrays():
    code = '{"key": ["value1", "value2"]}'
    result = js_to_json(code)
    assert result == '{"key": ["value1", "value2"]}'




def test_js_to_json_with_invalid_value():
    code = '{"key": 123}'
    result = js_to_json(code)
    assert result == '{"key": 123}'

