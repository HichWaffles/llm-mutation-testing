import re
import pytest
from hypothesis import given, strategies as st

# Import the function and helpers from the target module
from youtube_dl.utils import (
    unescapeHTML,
    compat_str,
    compat_html_entities,
    compat_html_entities_html5,
    compat_chr,
)


def test_none_input():
    assert unescapeHTML(None) is None


def test_type_assertion():
    with pytest.raises(AssertionError):
        unescapeHTML(123)  # not a compat_str
    with pytest.raises(AssertionError):
        unescapeHTML(b"bytes")  # not a compat_str


def test_known_named_entity():
    # '&amp;' should become '&'
    assert unescapeHTML("&amp;") == "&"
    # '&lt;' should become '<'
    assert unescapeHTML("&lt;") == "<"
    # '&gt;' should become '>'
    assert unescapeHTML("&gt;") == ">"


def test_numeric_decimal_entity():
    # '&#65;' is 'A'
    assert unescapeHTML("&#65;") == "A"
    # '&#0;' is the null character
    assert unescapeHTML("&#0;") == compat_chr(0)


def test_numeric_hex_entity_lowercase():
    # '&#x41;' is 'A'
    assert unescapeHTML("&#x41;") == "A"
    # mixed case hex (lower x, upper digit)
    assert unescapeHTML("&#x4A;") == "J"


def test_numeric_hex_entity_uppercase_X_unchanged():
    # Uppercase X is not recognized by the implementation, should remain unchanged
    assert unescapeHTML("&#X41;") == "&#X41;"


def test_invalid_numeric_entity_unchanged():
    # Invalid hex number should be left unchanged
    assert unescapeHTML("&#xZZ;") == "&#xZZ;"
    # Invalid decimal number (negative) should be left unchanged
    assert unescapeHTML("&#-1;") == "&#-1;"


def test_unknown_named_entity():
    # Entity not in any table should be returned literally
    assert unescapeHTML("&unknown;") == "&unknown;"


def test_html5_only_entity():
    # Pick an entity that exists only in the HTML5 table.
    # For example, 'NotEqualTilde' is present in html.entities.html5 but not in name2codepoint.
    entity = "NotEqualTilde"
    if f"{entity};" in compat_html_entities_html5:
        expected_char = compat_html_entities_html5[f"{entity};"]
        assert unescapeHTML(f"&{entity};") == expected_char
    else:
        pytest.skip("HTML5 test entity not available in this environment")


def test_multiple_entities():
    s = "a &amp; b &#x41; c &lt; d &unknown; e"
    expected = f"a & b A c < d &unknown; e"
    assert unescapeHTML(s) == expected


def test_ampersand_followed_by_ampersand():
    # The regex matches the second '&amp;' and replaces it, leaving "&&"
    s = "&&amp;"
    assert unescapeHTML(s) == "&&"


def test_entity_without_semicolon_is_untouched():
    # The implementation only matches entities that end with ';'
    s = "Fish &amp"
    assert unescapeHTML(s) == s


def test_idempotence():
    # Applying unescapeHTML twice should give the same result as once
    @given(st.text())
    def inner(text):
        first = unescapeHTML(text)
        second = unescapeHTML(first)
        assert second == first
    inner()


def test_regex_captures_correct_group():
    # Ensure the regex captures the entity including the trailing semicolon
    pattern = re.compile(r'&([^&;]+;)')
    m = pattern.search("&hello; world")
    assert m is not None
    # group(1) should be 'hello;'
    assert m.group(1) == "hello;"


def test_transform_returns_literal_for_unknown():
    # Directly test the fallback path of _htmlentity_transform via unescapeHTML
    # Use an entity that is not in any mapping and not numeric.
    unknown = "foobar"
    result = unescapeHTML(f"&{unknown};")
    assert result == f"&{unknown};"
