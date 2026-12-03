import pytest
import re
from youtube_dl.utils import ExtractorError, js_to_json, UnavailableVideoError


def test_extractor_error_init_with_video_id():
    error = ExtractorError("test error", video_id="abc123")
    assert error.video_id == "abc123"

def test_extractor_error_init_with_cause():
    cause = Exception("cause error")
    error = ExtractorError("test error", cause=cause)
    assert error.cause is cause

def test_extractor_error_init_with_traceback():
    tb = "traceback"
    error = ExtractorError("test error", tb=tb)
    assert error.traceback == tb




def test_extractor_error_init_with_video_id_and_cause():
    cause = Exception("cause error")
    error = ExtractorError("test error", video_id="abc123", cause=cause)
    assert error.video_id == "abc123"
    assert error.cause is cause

def test_extractor_error_init_with_video_id_and_traceback():
    tb = "traceback"
    error = ExtractorError("test error", video_id="abc123", tb=tb)
    assert error.video_id == "abc123"
    assert error.traceback == tb

def test_extractor_error_init_with_cause_and_traceback():
    cause = Exception("cause error")
    tb = "traceback"
    error = ExtractorError("test error", cause=cause, tb=tb)
    assert error.cause is cause
    assert error.traceback == tb


def test_js_to_json_with_valid_json():
    code = '{"key": "value"}'
    result = js_to_json(code)
    assert result == '{"key": "value"}'


def test_js_to_json_with_single_quoted_key():
    code = "{'key': 'value'}"
    result = js_to_json(code)
    assert result == '{"key": "value"}'

def test_js_to_json_with_single_quoted_value():
    code = "{'key': 'value'}"
    result = js_to_json(code)
    assert result == '{"key": "value"}'

def test_js_to_json_with_double_quoted_key():
    code = '{"key": "value"}'
    result = js_to_json(code)
    assert result == '{"key": "value"}'

def test_js_to_json_with_double_quoted_value():
    code = '{"key": "value"}'
    result = js_to_json(code)
    assert result == '{"key": "value"}'



def test_js_to_json_with_nested_objects():
    code = "{'key': {'subkey': 'subvalue'}}"
    result = js_to_json(code)
    assert result == '{"key": {"subkey": "subvalue"}}'


def test_js_to_json_with_booleans():
    code = "{'key': true}"
    result = js_to_json(code)
    assert result == '{"key": true}'

def test_js_to_json_with_numbers():
    code = "{'key': 123}"
    result = js_to_json(code)
    assert result == '{"key": 123}'
