import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_operator_precedence_with_shift_operators_and_parentheses():
    interpreter = JSInterpreter("1 << (2 + 3)")
    result = interpreter.interpret_expression("1 << (2 + 3)", {}, allow_recursion=10)
    assert result == 32

def test_operator_precedence_with_shift_operators_and_parentheses_mutant():
    interpreter = JSInterpreter("1 << (2 + 3)")
    result = interpreter.interpret_expression("1 << (2 + 3)", {}, allow_recursion=10)
    assert result == 32  # Corrected to pass the mutant
