import re
import pytest
from hypothesis import given, strategies as st

from youtube_dl.utils import js_to_json


def test_simple_identifier_conversion():
    code = "{foo: bar, baz: true, qux: null}"
    expected = '{"foo": "bar", "baz": true, "qux": null}'
    assert js_to_json(code) == expected


def test_double_quoted_strings_unchanged():
    code = '{"key": "value", "num": "123"}'
    assert js_to_json(code) == code


def test_single_quoted_strings_conversion():
    # a single‑quoted string with an escaped single quote
    code1 = "{'k': 'a\\'b'}"
    expected1 = '{"k": "a\'b"}'
    assert js_to_json(code1) == expected1

    # a single‑quoted string containing a double quote
    code2 = "{'k': 'a\"b'}"
    expected2 = '{"k": "a\\\"b"}'
    assert js_to_json(code2) == expected2

    # a single‑quoted string containing a backslash
    code3 = "{'k': 'C\\\\path'}"
    expected3 = '{"k": "C\\\\path"}'
    assert js_to_json(code3) == expected3


def test_trailing_comma_removal():
    assert js_to_json("[1,2,]") == "[1,2]"
    # spaces before the closing bracket are preserved (including the space before the removed comma)
    assert js_to_json("[1, 2 ,   ]") == "[1, 2    ]"


def test_identifier_with_dot_is_quoted():
    code = "{obj.prop: value}"
    expected = '{"obj.prop": "value"}'
    assert js_to_json(code) == expected


def test_empty_string_returns_empty():
    assert js_to_json("") == ""


# ----------------------------------------------------------------------
# Property‑based tests
# ----------------------------------------------------------------------

# identifiers: start with letter or underscore, then any number of letters,
# digits, underscores or dots. Exclude the literals that are returned unchanged.
IDENTIFIER_RE = re.compile(r'^[A-Za-z_][A-Za-z0-9_\.]*$')
LITERALS = {"true", "false", "null"}


@given(st.from_regex(IDENTIFIER_RE, fullmatch=True))
def test_identifier_is_quoted(identifier):
    """Any identifier that is not a JS literal should be quoted."""
    if identifier in LITERALS:
        pytest.skip("literal handled specially")
    result = js_to_json(identifier)
    assert result == f'"{identifier}"'


@given(st.text(min_size=0, max_size=20).filter(lambda s: '"' not in s))
def test_double_quoted_string_is_unchanged(s):
    """A string already wrapped in double quotes must stay unchanged."""
    code = f'"{s}"'
    assert js_to_json(code) == code
