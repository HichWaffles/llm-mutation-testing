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

def test_js_to_json_simple():
    code = '{"key": "value"}'
    assert js_to_json(code) == '{"key": "value"}'

def test_js_to_json_with_quotes():
    code = '{"key": "value with \'quotes\'"}'
    assert js_to_json(code) == '{"key": "value with \'quotes\'"}'




def test_js_to_json_with_complex_structure():
    code = '{"key": {"subkey": "subvalue"}, "array": [1, 2, 3]}'
    assert js_to_json(code) == '{"key": {"subkey": "subvalue"}, "array": [1, 2, 3]}'

def test_js_to_json_with_boolean_values():
    code = '{"key": true, "false_key": false}'
    assert js_to_json(code) == '{"key": true, "false_key": false}'

def test_js_to_json_with_null_values():
    code = '{"key": null}'
    assert js_to_json(code) == '{"key": null}'

def test_js_to_json_with_numbers():
    code = '{"key": 123.45}'
    assert js_to_json(code) == '{"key": 123.45}'
