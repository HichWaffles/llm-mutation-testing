import pytest
import re
from youtube_dl.utils import ExtractorError, js_to_json, UnavailableVideoError

def test_extractor_error_init_with_video_id():
    error = ExtractorError("Test error", video_id="abc123")
    assert str(error) == "abc123: Test error; please report this issue on https://yt-dl.org/bug . Be sure to call youtube-dl with the --verbose flag and include its complete output. Make sure you are using the latest version; type  youtube-dl -U  to update."

def test_extractor_error_init_with_cause():
    cause = Exception("Cause error")
    error = ExtractorError("Test error", cause=cause)
    assert str(error) == "Test error (caused by Exception('Cause error')); please report this issue on https://yt-dl.org/bug . Be sure to call youtube-dl with the --verbose flag and include its complete output. Make sure you are using the latest version; type  youtube-dl -U  to update."

def test_extractor_error_init_with_expected():
    error = ExtractorError("Test error", expected=True)
    assert str(error) == "Test error"

def test_js_to_json_with_simple_object():
    code = '{"key": "value"}'
    result = js_to_json(code)
    assert result == '{"key": "value"}'

def test_js_to_json_with_quoted_key():
    code = "{'key': 'value'}"
    result = js_to_json(code)
    assert result == '{"key": "value"}'

def test_js_to_json_with_quoted_value():
    code = '{"key": "value"}'
    result = js_to_json(code)
    assert result == '{"key": "value"}'

def test_js_to_json_with_nested_object():
    code = '{"key": {"nestedKey": "nestedValue"}}'
    result = js_to_json(code)
    assert result == '{"key": {"nestedKey": "nestedValue"}}'

def test_js_to_json_with_array():
    code = '{"key": ["value1", "value2"]}'
    result = js_to_json(code)
    assert result == '{"key": ["value1", "value2"]}'

def test_js_to_json_with_boolean():
    code = '{"key": true}'
    result = js_to_json(code)
    assert result == '{"key": true}'

def test_js_to_json_with_number():
    code = '{"key": 123}'
    result = js_to_json(code)
    assert result == '{"key": 123}'

def test_js_to_json_with_null():
    code = '{"key": null}'
    result = js_to_json(code)
    assert result == '{"key": null}'


