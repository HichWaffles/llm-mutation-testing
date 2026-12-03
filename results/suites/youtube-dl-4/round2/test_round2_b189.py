import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_parentheses_with_invalid_expression():
    interpreter = JSInterpreter("1 + (2 * 3")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("1 + (2 * 3", {}, True)

def test_parentheses_with_invalid_function_call():
    interpreter = JSInterpreter("Math.sqrt(4")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("Math.sqrt(4", {}, True)


def test_parentheses_with_invalid_index_access():
    interpreter = JSInterpreter("arr[0")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("arr[0", {"arr": []}, True)





def test_operator_precedence_with_parentheses():
    interpreter = JSInterpreter("(1 + 2) * 3")
    assert interpreter.interpret_expression("(1 + 2) * 3", {}, True) == 9

def test_operator_precedence_with_unary_operator():
    interpreter = JSInterpreter("-1 + 2")
    assert interpreter.interpret_expression("-1 + 2", {}, True) == 1

def test_operator_precedence_with_parentheses_and_modulus():
    interpreter = JSInterpreter("(1 + 2) % 3")
    assert interpreter.interpret_expression("(1 + 2) % 3", {}, True) == 0

def test_operator_precedence_with_parentheses_and_bitwise_operators():
    interpreter = JSInterpreter("(1 + 2) & 3")
    assert interpreter.interpret_expression("(1 + 2) & 3", {}, True) == 3

def test_operator_precedence_with_parentheses_and_shift_operators():
    interpreter = JSInterpreter("(1 + 2) << 1")
    assert interpreter.interpret_expression("(1 + 2) << 1", {}, True) == 6

def test_operator_precedence_with_parentheses_and_parentheses():
    interpreter = JSInterpreter("((1 + 2) * 3) * 4")
    assert interpreter.interpret_expression("((1 + 2) * 3) * 4", {}, True) == 36




def test_operator_precedence_with_parentheses_and_parentheses_and_parentheses():
    interpreter = JSInterpreter("(((1 + 2) * 3) * 4) * 5")
    assert interpreter.interpret_expression("(((1 + 2) * 3) * 4) * 5", {}, True) == 180

