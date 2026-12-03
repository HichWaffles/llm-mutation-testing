import re
from youtube_dl.utils import js_to_json

def test_js_to_json():
    assert js_to_json('"true"') == '"true"'
    assert js_to_json('"false"') == '"false"'
    assert js_to_json('"null"') == '"null"'
    assert js_to_json('"string"') == '"string"'
    assert js_to_json("'string'") == '"string"'
    assert js_to_json('"string with \\n newline"') == '"string with \\n newline"'
    assert js_to_json("'string with \\n newline'") == '"string with \\n newline"'
