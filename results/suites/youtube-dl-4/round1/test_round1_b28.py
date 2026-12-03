import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_operator_precedence_with_parentheses():
    interpreter = JSInterpreter("")
    local_vars = {}
    assert interpreter.interpret_expression("(2 + 3) * 4", local_vars, True) == 20














