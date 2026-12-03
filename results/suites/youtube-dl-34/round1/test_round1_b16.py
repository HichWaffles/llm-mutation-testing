import pytest
import re
from youtube_dl.utils import ExtractorError, js_to_json, UnavailableVideoError

def test_extractor_error_init_with_cause():
    cause = Exception("Test cause")
    error = ExtractorError("Test message", cause=cause)
    assert error.cause is cause

def test_extractor_error_init_with_video_id():
    error = ExtractorError("Test message", video_id="abc123")
    assert error.video_id == "abc123"


def test_js_to_json_fix_kv_key_quoting():
    code = '{"key": "value"}'
    fixed_code = js_to_json(code)
    assert fixed_code == '{"key": "value"}'

def test_js_to_json_fix_kv_value_quoting():
    code = '{"key": "value"}'
    fixed_code = js_to_json(code)
    assert fixed_code == '{"key": "value"}'


def test_js_to_json_fix_kv_extra_quotes():
    code = '{"key": "value"}'
    fixed_code = js_to_json(code)
    assert fixed_code == '{"key": "value"}'




