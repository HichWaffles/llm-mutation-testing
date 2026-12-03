import re
from youtube_dl.utils import js_to_json
import pytest
from hypothesis import given, strategies as st


def test_js_to_json_edge_cases():
    assert js_to_json('') == ''
    assert js_to_json('null') == 'null'
    assert js_to_json('true') == 'true'
    assert js_to_json('false') == 'false'
    assert js_to_json('"string"') == '"string"'
    assert js_to_json("'string'") == '"string"'


def test_js_to_json_complex():
    assert js_to_json('{"key": "value", "array": [1, 2, 3], "nested": {"a": 1, "b": 2}}') == '{"key": "value", "array": [1, 2, 3], "nested": {"a": 1, "b": 2}}'

