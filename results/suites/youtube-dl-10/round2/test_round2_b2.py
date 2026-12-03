import re
from youtube_dl.utils import js_to_json
import pytest
from hypothesis import given, strategies as st









@given(st.text())
def test_js_to_json_hypothesis(input_text):
    output = js_to_json(input_text)
    assert isinstance(output, str)
