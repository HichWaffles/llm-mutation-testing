import re
from youtube_dl.utils import js_to_json

def test_js_to_json_true():
    assert js_to_json('"true"') == '"true"'

def test_js_to_json_false():
    assert js_to_json('"false"') == '"false"'

def test_js_to_json_null():
    assert js_to_json('"null"') == '"null"'

def test_js_to_json_string():
    assert js_to_json('"hello"') == '"hello"'
