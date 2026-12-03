import pytest
import re
from youtube_dl.utils import unescapeHTML, compat_str, compat_html_entities, compat_html_entities_html5, compat_chr

def test_unescapeHTML_none():
    assert unescapeHTML(None) is None

def test_unescapeHTML_empty_string():
    assert unescapeHTML('') == ''

def test_unescapeHTML_no_entities():
    assert unescapeHTML('Hello, World!') == 'Hello, World!'

def test_unescapeHTML_named_entity():
    assert unescapeHTML('&amp;') == '&'
    assert unescapeHTML('&lt;') == '<'
    assert unescapeHTML('&gt;') == '>'
    assert unescapeHTML('&quot;') == '"'
    assert unescapeHTML('&apos;') == "'"
