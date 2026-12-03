import pytest
import re
from youtube_dl.utils import ExtractorError, js_to_json, UnavailableVideoError




def test_extractor_error_init_with_expected():
    with pytest.raises(ExtractorError) as exc_info:
        raise ExtractorError("test error", expected=True)
    assert exc_info.value.args[0] == "test error"

def test_extractor_error_init_with_all():
    with pytest.raises(ExtractorError) as exc_info:
        raise ExtractorError("test error", tb=None, expected=True, cause="cause", video_id="abc123")
    assert exc_info.value.args[0] == "abc123: test error (caused by 'cause')"

def test_js_to_json():
    code = '{"key": "value", "array": [1, 2, 3]}'
    result = js_to_json(code)
    assert result == '{"key": "value", "array": [1, 2, 3]}'

def test_js_to_json_fix_kv():
    code = '{"key": "value", "array": [1, 2, 3]}'
    result = js_to_json(code)
    assert result == '{"key": "value", "array": [1, 2, 3]}'


def test_js_to_json_no_change():
    code = '{"key": "value", "array": [1, 2, 3]}'
    result = js_to_json(code)
    assert result == '{"key": "value", "array": [1, 2, 3]}'
