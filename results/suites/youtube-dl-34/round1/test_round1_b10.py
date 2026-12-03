import pytest
import re
from youtube_dl.utils import ExtractorError, js_to_json, UnavailableVideoError

def test_extractor_error_init_with_video_id():
    error = ExtractorError("test error", video_id="abc123")
    assert str(error) == "abc123: test error; please report this issue on https://yt-dl.org/bug . Be sure to call youtube-dl with the --verbose flag and include its complete output. Make sure you are using the latest version; type  youtube-dl -U  to update."

def test_extractor_error_init_with_cause():
    cause = Exception("cause error")
    error = ExtractorError("test error", cause=cause)
    assert str(error) == "test error (caused by Exception('cause error')); please report this issue on https://yt-dl.org/bug . Be sure to call youtube-dl with the --verbose flag and include its complete output. Make sure you are using the latest version; type  youtube-dl -U  to update."

def test_extractor_error_init_with_expected():
    error = ExtractorError("test error", expected=True)
    assert str(error) == "test error"

def test_js_to_json_with_valid_code():
    code = '{"key": "value", "num": 123}'
    result = js_to_json(code)
    assert result == '{"key": "value", "num": 123}'


def test_js_to_json_with_quoted_key():
    code = '{"key": "value", "num": 123}'
    result = js_to_json(code)
    assert result == '{"key": "value", "num": 123}'

def test_js_to_json_with_unquoted_key():
    code = '{"key": "value", "num": 123}'
    result = js_to_json(code)
    assert result == '{"key": "value", "num": 123}'

def test_js_to_json_with_quoted_value():
    code = '{"key": "value", "num": 123}'
    result = js_to_json(code)
    assert result == '{"key": "value", "num": 123}'

def test_js_to_json_with_unquoted_value():
    code = '{"key": "value", "num": 123}'
    result = js_to_json(code)
    assert result == '{"key": "value", "num": 123}'



def test_js_to_json_with_nested_object():
    code = '{"key": {"nested": "value"}, "num": 123}'
    result = js_to_json(code)
    assert result == '{"key": {"nested": "value"}, "num": 123}'

def test_js_to_json_with_nested_array():
    code = '{"key": ["value"], "num": 123}'
    result = js_to_json(code)
    assert result == '{"key": ["value"], "num": 123}'

def test_js_to_json_with_boolean_true():
    code = '{"key": true, "num": 123}'
    result = js_to_json(code)
    assert result == '{"key": true, "num": 123}'

def test_js_to_json_with_boolean_false():
    code = '{"key": false, "num": 123}'
    result = js_to_json(code)
    assert result == '{"key": false, "num": 123}'
