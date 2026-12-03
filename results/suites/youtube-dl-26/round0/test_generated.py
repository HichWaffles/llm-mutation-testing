import re
import pytest
from youtube_dl.utils import js_to_json




def test_js_to_json_empty_string():
    code = ""
    expected = ""
    assert js_to_json(code) == expected

def test_js_to_json_whitespace():
    code = "    {    }    "
    expected = "    {    }    "
    assert js_to_json(code) == expected
