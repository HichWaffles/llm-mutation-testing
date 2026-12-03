import pytest
from youtube_dl.utils import ExtractorError, js_to_json, UnavailableVideoError

def test_extractor_error_init_default_values():
    error = ExtractorError("test error")
    assert not hasattr(error, 'expected')
    assert isinstance(error.traceback, type(None))
    assert len(error.exc_info) == 3 and error.exc_info[0] is None
    assert isinstance(error.cause, type(None))
    assert isinstance(error.video_id, type(None))


def test_extractor_error_init_traceback():
    tb = "traceback"
    error = ExtractorError("test error", tb=tb)
    assert error.traceback == tb

def test_extractor_error_init_cause():
    cause = Exception("cause exception")
    error = ExtractorError("test error", cause=cause)
    assert error.cause == cause

def test_extractor_error_init_video_id():
    video_id = "video12345"
    error = ExtractorError("test error", video_id=video_id)
    assert error.video_id == video_id

# Fixing js_to_json tests based on the implementation details provided in utils.py
def test_js_to_json_fix_kv_simple_case():
    code = '{"key": "value"}'
    result = js_to_json(code)
    assert result == '{"key": "value"}'

def test_js_to_json_fix_kv_single_quoted_key():
    code = "{'key': 'value'}"
    result = js_to_json(code)
    assert result == '{"key": "value"}'


