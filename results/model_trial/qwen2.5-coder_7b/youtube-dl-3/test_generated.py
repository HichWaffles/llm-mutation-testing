import pytest
import re
from hypothesis import given, strategies as st
from youtube_dl.utils import unescapeHTML

# Test normal inputs
def test_unescapeHTML_normal():
    assert unescapeHTML('&amp;') == '&'
    assert unescapeHTML('&lt;') == '<'
    assert unescapeHTML('&gt;') == '>'
    assert unescapeHTML('&quot;') == '"'
    assert unescapeHTML('&apos;') == "'"
    assert unescapeHTML('&#39;') == "'"
    assert unescapeHTML('&#x27;') == "'"
    assert unescapeHTML('&#x22;') == '"'
    assert unescapeHTML('&#60;') == '<'
    assert unescapeHTML('&#62;') == '>'

# Test edge cases

# Test boundary values
def test_unescapeHTML_boundary_values():
    assert unescapeHTML('&#0;') == '\x00'
    assert unescapeHTML('&#127;') == '\x7F'
    assert unescapeHTML('&#128;') == '\x80'
    assert unescapeHTML('&#255;') == '\xFF'

# Test error paths

# Test Hypothesis property tests
