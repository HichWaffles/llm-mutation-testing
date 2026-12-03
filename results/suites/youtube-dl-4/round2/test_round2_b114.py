import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_parentheses_with_invalid_expression():
    interpreter = JSInterpreter("")
