import re
import pytest
from youtube_dl.utils import js_to_json








def test_string_with_comment():
    code = '"Hello/* comment */World"'
    expected = '"Hello/* comment */World"'
    assert js_to_json(code) == expected
