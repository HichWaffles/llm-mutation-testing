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

def test_js_to_json_fix_kv():
    code = '{"key": "value"}'
    result = js_to_json(code)
    assert result == '{"key": "value"}'

def test_js_to_json_fix_kv_with_single_quoted_key():
    code = "{'key': 'value'}"
    result = js_to_json(code)
    assert result == '{"key": "value"}'


def test_js_to_json_fix_kv_with_extra_quotes():
    code = "{'key': 'value'}"
    result = js_to_json(code)
    assert result == '{"key": "value"}'


def test_js_to_json_fix_kv_with_non_string_value():
    code = '{"key": 1}'
    result = js_to_json(code)
    assert result == '{"key": 1}'

def test_js_to_json_fix_kv_with_nested_object():
    code = '{"key": {"nested": "value"}}'
    result = js_to_json(code)
    assert result == '{"key": {"nested": "value"}}'

def test_js_to_json_fix_kv_with_nested_array():
    code = '{"key": ["value"]}'
    result = js_to_json(code)
    assert result == '{"key": ["value"]}'



