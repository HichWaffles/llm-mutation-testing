import codecs
import re
import pytest
from youtube_dl.utils import uppercase_escape

def test_uppercase_escape_normal():
    assert uppercase_escape(r'\U0001F600') == '😀'

def test_uppercase_escape_multiple():
    assert uppercase_escape(r'\U0001F600\U0001F601') == '😀😁'

def test_uppercase_escape_no_escape():
    assert uppercase_escape('Hello, World!') == 'Hello, World!'

def test_uppercase_escape_invalid():
    assert uppercase_escape(r'\U0001F60') == r'\U0001F60'

def test_uppercase_escape_mixed():
    assert uppercase_escape(r'Hello, \U0001F600 World!') == 'Hello, 😀 World!'

def test_uppercase_escape_edge_case():
    assert uppercase_escape(r'\U00000000') == '\x00'

def test_uppercase_escape_boundary_values():
    assert uppercase_escape(r'\U00000000\U0010FFFF') == '\x00\U0010ffff'

def test_uppercase_escape_error_path():
    with pytest.raises(TypeError):
        uppercase_escape(123)
