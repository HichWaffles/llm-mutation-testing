import pytest
import re
from youtube_dl.utils import unescapeHTML, compat_str, compat_html_entities, compat_html_entities_html5, compat_chr

def test_unescapeHTML_type_check():
    # EQUIVALENT: M1: The type check uses 'is' instead of '=='
    with pytest.raises(AssertionError):
        unescapeHTML(123)

def test_unescapeHTML_non_string_input():
    # EQUIVALENT: M1: The type check uses 'is' instead of '=='
    with pytest.raises(AssertionError):
        unescapeHTML(b'&amp;')

def test_unescapeHTML_named_entity_with_space():
    # EQUIVALENT: M1: The type check uses 'is' instead of '=='
    assert unescapeHTML('Hello &amp; World;') == 'Hello & World;'

def test_unescapeHTML_numeric_entity_with_space():
    # EQUIVALENT: M1: The type check uses 'is' instead of '=='
    assert unescapeHTML('Hello &#38; World;') == 'Hello & World;'

def test_unescapeHTML_hex_numeric_entity_with_space():
    # EQUIVALENT: M1: The type check uses 'is' instead of '=='
    assert unescapeHTML('Hello &#x26; World;') == 'Hello & World;'

def test_unescapeHTML_unknown_entity():
    # EQUIVALENT: M1: The type check uses 'is' instead of '=='
    assert unescapeHTML('Hello &unknown;') == 'Hello &unknown;'

def test_unescapeHTML_empty_entity():
    # EQUIVALENT: M1: The type check uses 'is' instead of '=='
    assert unescapeHTML('Hello &;') == 'Hello &;'

def test_unescapeHTML_entity_with_semicolon():
    # EQUIVALENT: M1: The type check uses 'is' instead of '=='
    assert unescapeHTML('Hello &amp;') == 'Hello &'

def test_unescapeHTML_entity_without_semicolon():
    # EQUIVALENT: M1: The type check uses 'is' instead of '=='
    assert unescapeHTML('Hello &Eacuteric') == 'Hello &Eacuteric'

def test_unescapeHTML_entity_with_space_and_semicolon():
    # EQUIVALENT: M1: The type check uses 'is' instead of '=='
    assert unescapeHTML('Hello &amp; World;') == 'Hello & World;'

def test_unescapeHTML_entity_with_space_and_numeric_entity():
    # EQUIVALENT: M1: The type check uses 'is' instead of '=='
    assert unescapeHTML('Hello &amp; 123;') == 'Hello & 123;'

def test_unescapeHTML_entity_with_space_and_hex_numeric_entity():
    # EQUIVALENT: M1: The type check uses 'is' instead of '=='
    assert unescapeHTML('Hello &amp; #x26;') == 'Hello & #x26;'

def test_unescapeHTML_entity_with_space_and_unknown_entity():
    # EQUIVALENT: M1: The type check uses 'is' instead of '=='
    assert unescapeHTML('Hello &amp; unknown;') == 'Hello & unknown;'

def test_unescapeHTML_entity_with_space_and_empty_entity():
    # EQUIVALENT: M1: The type check uses 'is' instead of '=='
    assert unescapeHTML('Hello &amp; ;') == 'Hello & ;'
