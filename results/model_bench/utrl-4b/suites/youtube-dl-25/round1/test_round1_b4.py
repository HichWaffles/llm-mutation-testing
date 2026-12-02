import re
import pytest
from youtube_dl.utils import js_to_json

def test_js_to_json_true():
    result = js_to_json('true')
    assert result == 'true'
