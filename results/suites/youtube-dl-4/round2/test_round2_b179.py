import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_empty_expression():
    interpreter = JSInterpreter('')
    local_vars = {}
    assert interpreter.interpret_expression('', local_vars, allow_recursion=True) is None






