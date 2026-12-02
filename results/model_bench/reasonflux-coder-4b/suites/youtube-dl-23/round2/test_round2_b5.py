import re
import pytest
from youtube_dl.utils import js_to_json

def test_m41():
    code = '123:'
    result = js_to_json(code)
    assert result == '"123":'

def test_m42():
    code = '123:'
    result = js_to_json(code)
    assert result == '"123":'


def test_m44():
    code = '"abc"'
    result = js_to_json(code)
    assert result == '"abc"'





