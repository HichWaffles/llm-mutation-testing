import re
import pytest
from youtube_dl.utils import js_to_json


def test_js_to_json_quoted_strings():
    assert js_to_json('"\\n"') == '"\\n"'
    assert js_to_json('"\\t"') == '"\\t"'
    assert js_to_json('"\\r"') == '"\\r"'
    assert js_to_json('"\\b"') == '"\\b"'
    assert js_to_json('"\\f"') == '"\\f"'
    assert js_to_json('"\\x1A"') == '"\\u001A"'
    assert js_to_json('"\\u001A"') == '"\\u001A"'
    assert js_to_json('"\\u0000"') == '"\\u0000"'




def test_js_to_json_hypothesis():
    from hypothesis import given, strategies as st

    @given(st.text(alphabet=st.characters(whitelist_categories=('Lu', 'Ll', 'Nd', 'Pc'), blacklist_characters=('\'', '"', '(', ')', '{', '}', '[', ']', ':', ',', '.', '!', '?', ';', '<', '>', '=', '+', '-', '*', '/', '\\', '|', '&', '^', '%', '$', '#', '@', '`', '~', ' ')), min_size=1, max_size=100))
    def test_js_to_json_hypothesis(text):
        result = js_to_json(text)
        assert isinstance(result, str)
