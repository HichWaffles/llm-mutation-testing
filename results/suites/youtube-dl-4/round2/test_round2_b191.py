import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    interpreter = JSInterpreter("")
    assert interpreter.interpret_expression("", {}, 1) is None

def test_parentheses_expression():
    interpreter = JSInterpreter("(1 + 2)")
    assert interpreter.interpret_expression("(1 + 2)", {}, 1) == 3

def test_variable_access():
    interpreter = JSInterpreter("x", {"x": 42})
    assert interpreter.interpret_expression("x", {"x": 42}, 1) == 42

def test_json_parsing():
    interpreter = JSInterpreter('"hello"')
    assert interpreter.interpret_expression('"hello"', {}, 1) == "hello"

def test_member_access():
    interpreter = JSInterpreter("arr[1]", {"arr": [0, 1, 2]})
    assert interpreter.interpret_expression("arr[1]", {"arr": [0, 1, 2]}, 1) == 1


def test_assignment():
    interpreter = JSInterpreter("x = 42", {})
    assert interpreter.interpret_expression("x = 42", {}, 1) == 42

def test_operator_addition():
    interpreter = JSInterpreter("1 + 2")
    assert interpreter.interpret_expression("1 + 2", {}, 1) == 3

def test_operator_subtraction():
    interpreter = JSInterpreter("5 - 3")
    assert interpreter.interpret_expression("5 - 3", {}, 1) == 2

def test_operator_multiplication():
    interpreter = JSInterpreter("2 * 3")
    assert interpreter.interpret_expression("2 * 3", {}, 1) == 6

def test_operator_division():
    interpreter = JSInterpreter("10 / 2")
    assert interpreter.interpret_expression("10 / 2", {}, 1) == 5.0

def test_operator_modulus():
    interpreter = JSInterpreter("10 % 3")
    assert interpreter.interpret_expression("10 % 3", {}, 1) == 1


def test_operator_bitwise_and():
    interpreter = JSInterpreter("5 & 3")
    assert interpreter.interpret_expression("5 & 3", {}, 1) == 1

def test_operator_bitwise_or():
    interpreter = JSInterpreter("5 | 3")
    assert interpreter.interpret_expression("5 | 3", {}, 1) == 7

def test_operator_bitwise_xor():
    interpreter = JSInterpreter("5 ^ 3")
    assert interpreter.interpret_expression("5 ^ 3", {}, 1) == 6

def test_operator_bitwise_left_shift():
    interpreter = JSInterpreter("5 << 1")
    assert interpreter.interpret_expression("5 << 1", {}, 1) == 10

def test_operator_bitwise_right_shift():
    interpreter = JSInterpreter("5 >> 1")
    assert interpreter.interpret_expression("5 >> 1", {}, 1) == 2



























