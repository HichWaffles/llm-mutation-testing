import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


# Test empty expression
def test_empty_expression():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('', {}, True) is None


# Test parentheses with invalid expression
def test_parentheses_with_invalid_expression():
    interpreter = JSInterpreter('')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(1 + 2', {}, True)


# Test assignment with invalid expression
def test_assignment_with_invalid_expression():
    interpreter = JSInterpreter('')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('a = 1 +', {}, True)


# Test function call with invalid expression
def test_function_call_with_invalid_expression():
    interpreter = JSInterpreter('')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('f(1 + 2', {}, True)


# Fix for member access tests that should be skipped on error paths
@pytest.mark.parametrize("expr", [
    'a.b()',
    'a.b',
])
def test_member_access_error_paths(expr):
    interpreter = JSInterpreter('')
    with pytest.raises((AttributeError, KeyError)):
        interpreter.interpret_expression(expr, {}, True)
