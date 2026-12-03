import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_operator_precedence_with_parentheses_and_bitwise_operators():
    interpreter = JSInterpreter("2 & 3 | 4")
    result = interpreter.interpret_expression("2 & 3 | 4", {}, allow_recursion=10)
    assert result == 6

def test_operator_precedence_with_parentheses_and_shift_operators():
    interpreter = JSInterpreter("2 << 3 >> 1")
    result = interpreter.interpret_expression("2 << 3 >> 1", {}, allow_recursion=10)
    assert result == 8

def test_operator_precedence_with_parentheses_and_parentheses():
    interpreter = JSInterpreter("((2 + 3) * 4)")
    result = interpreter.interpret_expression("((2 + 3) * 4)", {}, allow_recursion=10)
    assert result == 20


def test_operator_precedence_with_parentheses_and_bitwise_operators_and_parentheses():
    interpreter = JSInterpreter("(2 & 3) | (4 & 5)")
    result = interpreter.interpret_expression("(2 & 3) | (4 & 5)", {}, allow_recursion=10)
    assert result == 6


def test_operator_precedence_with_parentheses_and_parentheses_and_parentheses():
    interpreter = JSInterpreter("(((2 + 3) * 4) + 5)")
    result = interpreter.interpret_expression("(((2 + 3) * 4) + 5)", {}, allow_recursion=10)
    assert result == 25










def test_operator_precedence_with_parentheses_and_bitwise_operators_and_parentheses_and_parentheses_and_parentheses_and_parentheses_and_parentheses():
    interpreter = JSInterpreter("(2 & 3) | (4 & 5) + 6 + 7")
    result = interpreter.interpret_expression("(2 & 3) | (4 & 5) + 6 + 7", {}, allow_recursion=10)
    assert result == 19








