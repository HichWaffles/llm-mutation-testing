import re
from youtube_dl.utils import js_to_json
import pytest
from hypothesis import given, strategies as st

def test_js_to_json_true_false_null():
    assert js_to_json('true') == 'true'
    assert js_to_json('false') == 'false'
    assert js_to_json('null') == 'null'

def test_js_to_json_strings():
    assert js_to_json('"hello"') == '"hello"'
    assert js_to_json("'hello'") == '"hello"'



