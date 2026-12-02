import re
import pytest
from youtube_dl.utils import js_to_json


def test_js_to_json_handles_true_false_null():
    code = '"true", "false", "null"'
    result = js_to_json(code)
    # Original code should leave true/false/null as-is
    assert result == '"true", "false", "null"'





def test_hex_number_conversion():
    input_code = '0x1A: 26'
    result = js_to_json(input_code)
    assert result == '"26": 26'




def test_unrecognized_integer_bases():
    input_code = '0x1a: 26'
    result = js_to_json(input_code)
    assert result == '"26": 26' # base=16 should still work even if regex changes
