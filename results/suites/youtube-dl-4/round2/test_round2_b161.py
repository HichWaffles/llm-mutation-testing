import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_operator_precedence_with_parentheses_and_modulus_and_parentheses():
    interpreter = JSInterpreter("(1 + 2) * 3")
    result = interpreter.interpret_expression("(1 + 2) * 3", {}, True)
    assert result == 9


def test_operator_precedence_with_parentheses_and_bitwise_operators_and_parentheses():
    interpreter = JSInterpreter("(1 & 2) | 3")
    result = interpreter.interpret_expression("(1 & 2) | 3", {}, True)
    assert result == 3



def test_operator_precedence_with_parentheses_and_parentheses():
    interpreter = JSInterpreter("((1 + 2) * 3)")
    result = interpreter.interpret_expression("((1 + 2) * 3)", {}, True)
    assert result == 9

def test_operator_precedence_with_parentheses_and_parentheses_and_parentheses():
    interpreter = JSInterpreter("(((1 + 2) * 3))")
    result = interpreter.interpret_expression("(((1 + 2) * 3))", {}, True)
    assert result == 9




