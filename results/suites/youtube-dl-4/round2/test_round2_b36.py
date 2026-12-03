import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_empty_expression():
    interpreter = JSInterpreter('')
    local_vars = {}
    result = interpreter.interpret_expression('', local_vars, allow_recursion=True)
    assert result is None




@pytest.mark.parametrize("expr", [
    '(1 + 2)',
    '((1 + 2))',
    '(((1 + 2)))'
])
def test_simple_arithmetic_in_parens(expr):
    interpreter = JSInterpreter('')
    local_vars = {}
    result = interpreter.interpret_expression(expr, local_vars, allow_recursion=True)
    assert result == 3


@pytest.mark.parametrize("value", [42, -7, 0])
def test_integer_literal(value):
    expr = str(value)
    interpreter = JSInterpreter('')
    local_vars = {}
    result = interpreter.interpret_expression(expr, local_vars, allow_recursion=True)
    assert result == value


@pytest.mark.parametrize("var_name", ['a', '_', '__x'])
def test_variable_access(var_name):
    interpreter = JSInterpreter('')
    local_vars = {var_name: 42}
    result = interpreter.interpret_expression(var_name, local_vars, allow_recursion=True)
    assert result == 42
