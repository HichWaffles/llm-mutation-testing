import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_operator_precedence_with_shift_operators_and_parentheses():
    interpreter = JSInterpreter("2 << (3 + 1)")
    result = interpreter.interpret_expression("2 << (3 + 1)", {}, allow_recursion=10)
    assert result == 32

def test_operator_precedence_with_shift_operators_and_parentheses_mutant():
    interpreter = JSInterpreter("2 << (3 + 1)")
    result = interpreter.interpret_expression("2 << (3 + 1)", {}, allow_recursion=10)
    assert result == 32  # Corrected mutant M144: shift left by 5 instead of 4
