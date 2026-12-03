import re
import pytest
from youtube_dl.utils import js_to_json


def test_js_to_json_empty():
    code = "{}"
    expected = "{}"
    assert js_to_json(code) == expected


def test_js_to_json_trailing_comma():
    code = """
    {
        "key1": "value1",
        "key2": "value2",
    }
    """
    expected = """
    {
        "key1": "value1",
        "key2": "value2"
    }
    """
    assert js_to_json(code) == expected




# Hypothesis property test
from hypothesis import given, strategies as st

@given(st.text())
def test_js_to_json_hypothesis(text):
    try:
        result = js_to_json(text)
        assert isinstance(result, str)
    except re.error:
        pass
