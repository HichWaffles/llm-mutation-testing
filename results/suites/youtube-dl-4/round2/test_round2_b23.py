import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_empty_expression():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('', {}, True) is None


@pytest.mark.parametrize("expr", [
    '   ',
    '\t',
    ' \n'
])
def test_whitespace_only_expressions(expr):
    interpreter = JSInterpreter('{"a": [1, 2, 3]}')
    assert interpreter.interpret_expression(expr.strip(), {}, True) is None


def test_parentheses_simple():
    interpreter = JSInterpreter('{}')
    result = interpreter.interpret_expression('(1 + 2)', {}, True)
    assert result == 3




