import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_operator_precedence_with_parentheses_and_bitwise_operators():
    interpreter = JSInterpreter("2 & 3 | 4")
    result = interpreter.interpret_expression("2 & 3 | 4", {}, 10)
    assert result == 6

def test_operator_precedence_with_parentheses_and_shift_operators():
    interpreter = JSInterpreter("2 << 3 >> 1")
    result = interpreter.interpret_expression("2 << 3 >> 1", {}, 10)
    assert result == 8






