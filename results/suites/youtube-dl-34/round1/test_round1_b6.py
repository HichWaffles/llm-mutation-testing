import pytest
import re
from youtube_dl.utils import ExtractorError, js_to_json, UnavailableVideoError


def test_js_to_json():
    code = '{"key": "value"}'
    assert js_to_json(code) == '{"key": "value"}'

    code = '{"key": "value", "nested": {"subkey": "subvalue"}}'
    assert js_to_json(code) == '{"key": "value", "nested": {"subkey": "subvalue"}}'

    code = '{"key": "value", "nested": {"subkey": "subvalue", "array": [1, 2, 3]}}'
    assert js_to_json(code) == '{"key": "value", "nested": {"subkey": "subvalue", "array": [1, 2, 3]}}'

    code = '{"key": "value", "nested": {"subkey": "subvalue", "array": [1, 2, 3]}}'
    assert js_to_json(code) == '{"key": "value", "nested": {"subkey": "subvalue", "array": [1, 2, 3]}}'










