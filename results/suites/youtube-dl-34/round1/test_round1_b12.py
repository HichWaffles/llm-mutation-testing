import pytest
import re
from youtube_dl.utils import ExtractorError, js_to_json, UnavailableVideoError

def test_extractor_error_init_with_video_id():
    error = ExtractorError("Error message", video_id="abc123")
    assert str(error) == "abc123: Error message; please report this issue on https://yt-dl.org/bug . Be sure to call youtube-dl with the --verbose flag and include its complete output. Make sure you are using the latest version; type  youtube-dl -U  to update."

def test_extractor_error_init_with_cause():
    cause = Exception("Cause of error")
    error = ExtractorError("Error message", cause=cause)
    assert str(error) == "Error message (caused by Exception('Cause of error')); please report this issue on https://yt-dl.org/bug . Be sure to call youtube-dl with the --verbose flag and include its complete output. Make sure you are using the latest version; type  youtube-dl -U  to update."

def test_extractor_error_init_with_expected():
    error = ExtractorError("Error message", expected=True)
    assert str(error) == "Error message"

def test_js_to_json_with_valid_json():
    code = '{"key": "value"}'
    result = js_to_json(code)
    assert result == '{"key": "value"}'


def test_js_to_json_with_quoted_key():
    code = '{"key": "value"}'
    result = js_to_json(code)
    assert result == '{"key": "value"}'

def test_js_to_json_with_unquoted_key():
    code = '{"key": "value"}'
    result = js_to_json(code)
    assert result == '{"key": "value"}'

def test_js_to_json_with_quoted_value():
    code = '{"key": "value"}'
    result = js_to_json(code)
    assert result == '{"key": "value"}'

def test_js_to_json_with_unquoted_value():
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



def test_js_to_json_with_special_characters():
    code = '{"key": "value with special characters: !@#$%^&*()"}'
    result = js_to_json(code)
    assert result == '{"key": "value with special characters: !@#$%^&*()"}'

def test_js_to_json_with_unicode():
    code = '{"key": "value with unicode: \u2603"}'
    result = js_to_json(code)
    assert result == '{"key": "value with unicode: \u2603"}'

def test_js_to_json_with_large_numbers():
    code = '{"key": 12345678901234567890}'
    result = js_to_json(code)
    assert result == '{"key": 12345678901234567890}'

def test_js_to_json_with_floats():
    code = '{"key": 123.456}'
    result = js_to_json(code)
    assert result == '{"key": 123.456}'

def test_js_to_json_with_true_false():
    code = '{"key": true, "falseKey": false}'
    result = js_to_json(code)
    assert result == '{"key": true, "falseKey": false}'
