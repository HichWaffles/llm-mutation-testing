import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_operator_precedence_with_parentheses():
    interpreter = JSInterpreter("")
    local_vars = {}
    assert interpreter.interpret_expression("(1 + 2) * 3", local_vars, 1) == 9







