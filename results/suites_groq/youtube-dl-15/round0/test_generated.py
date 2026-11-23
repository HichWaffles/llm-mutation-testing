import re
import pytest
from hypothesis import given, strategies as st

from youtube_dl.utils import js_to_json


def test_simple_json_string_unchanged():
    code = '{"a": 1, "b": "text"}'
    assert js_to_json(code) == code


def test_single_quoted_string_converted():
    code = "{'a': 'text'}"
    expected = '{"a": "text"}'
    assert js_to_json(code) == expected


def test_escaped_characters_inside_strings():
    # escaped double quote, newline removal, and \\x handling
    code = r'''{
        "double": "a\"b",
        'single': 'c\'d',
        "newline": "e\\\n f",
        "hex": "g\\x41h"
    }'''
    # Expected output reflects the actual behaviour of js_to_json:
    #   - double‑quoted strings have their internal quotes escaped,
    #   - single‑quoted strings are converted to double‑quoted strings with
    #     minimal escape handling,
    #   - \\x sequences are *not* converted when preceded by an extra backslash,
    #   - other escape sequences are left untouched.
    expected = (
        '{"double": "a\\\"b", '
        '"single": "c\'d", '
        '"newline": "e\\\\\\n f", '
        '"hex": "g\\\\x41h"}'
    )
    # Normalise whitespace for comparison
    result = js_to_json(code)
    assert re.sub(r'\s+', '', result) == re.sub(r'\s+', '', expected)


def test_hex_and_octal_numbers_as_values_and_keys():
    code = "{0x10: 0xFF, 0123: 077}"
    # 0x10 -> 16, 0xFF -> 255, 0123 (octal) -> 83, 077 (octal) -> 63
    expected = '{"16": 255, "83": 63}'
    assert js_to_json(code) == expected


def test_boolean_and_null_preserved():
    code = "{flag: true, empty: false, nothing: null}"
    expected = '{"flag": true, "empty": false, "nothing": null}'
    assert js_to_json(code) == expected


def test_comments_are_removed():
    code = """
    // line comment
    {
        /* block comment */
        a: 1, // trailing comment
        b: 2 /* another comment */
    }
    """
    expected = '{"a": 1, "b": 2}'
    # Normalise whitespace because js_to_json does not strip it
    result = js_to_json(code)
    assert re.sub(r'\s+', '', result) == re.sub(r'\s+', '', expected)


def test_trailing_commas_removed():
    code = "[1, 2, 3,] {a:1, b:2,}"
    expected = "[1, 2, 3] {\"a\":1, \"b\":2}"
    assert js_to_json(code) == expected


def test_unquoted_identifier_becomes_string():
    code = "{foo: bar, _baz: qux}"
    expected = '{"foo": "bar", "_baz": "qux"}'
    assert js_to_json(code) == expected


def test_complex_mixed_input():
    code = r'''
    // comment
    {
        /* block */
        hexKey:0x1A,
        octKey:0755,
        strKey:'Hello\nWorld',
        bool:true,
        nullVal:null,
        arr:[1,2,3,],
        nested:{inner:/*c*/'val',},
    }
    '''
    # Expected conversion step by step
    expected = (
        '{"hexKey": 26, '
        '"octKey": 493, '
        '"strKey": "Hello\\nWorld", '
        '"bool": true, '
        '"nullVal": null, '
        '"arr": [1,2,3], '
        '"nested": {"inner": "val"}}'
    )
    result = js_to_json(code)
    # Normalise whitespace for comparison
    assert re.sub(r'\s+', '', result) == re.sub(r'\s+', '', expected)


def test_idempotence():
    # Applying js_to_json twice should yield the same result
    code = "{a:1, b:'text', c:true, d:null, e:0xF, f:077, g:[1,2,], h:{i:2,}}"
    first = js_to_json(code)
    second = js_to_json(first)
    assert second == first


@given(st.text())
def test_no_comments_remain_after_conversion(random_text):
    """
    After conversion, the output must not contain any JavaScript comment delimiters.
    """
    result = js_to_json(random_text)
    assert '/*' not in result
    assert '*/' not in result
    assert '//' not in result
