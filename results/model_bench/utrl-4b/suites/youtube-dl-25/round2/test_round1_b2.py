import re
import pytest
from youtube_dl.utils import js_to_json

def test_js_to_json_m11():
    # Test input: '0x12' should be converted to 18 (as a number, not quoted)
    code = "0x12"
    expected = "18"
    result = js_to_json(code)
    assert result == expected

def test_js_to_json_m12():
    # Test input: '0x123' should be converted to 291 (as a number, not quoted)
    code = "0x123"
    expected = "291"
    result = js_to_json(code)
    assert result == expected

def test_js_to_json_m13():
    # Test input: '077' should be converted to 63 (as a number, not quoted)
    code = "077"
    expected = "63"
    result = js_to_json(code)
    assert result == expected


def test_js_to_json_m15():
    # Test input: '123:' should be converted to "123": (as a key-value pair)
    code = "123:"
    expected = '"123":'
    result = js_to_json(code)
    assert result == expected


def test_js_to_json_m17():
    # Test input: '123:' should be converted to "123": (as a key-value pair)
    code = "123:"
    expected = '"123":'
    result = js_to_json(code)
    assert result == expected


def test_js_to_json_m19():
    # Test input: '123:' should be converted to "123": (as a key-value pair)
    code = "123:"
    expected = '"123":'
    result = js_to_json(code)
    assert result == expected

def test_js_to_json_m20():
    # Test input: '123:' should be converted to "123": (as a key-value pair)
    code = "123:"
    expected = '"123":'
    result = js_to_json(code)
    assert result == expected
