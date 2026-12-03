import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    interpreter = JSInterpreter("")
    assert interpreter.interpret_expression("", {}, True) is None

def test_parentheses():
    interpreter = JSInterpreter("(1 + 1)")
    assert interpreter.interpret_expression("(1 + 1)", {}, True) == 2

def test_assignment():
    interpreter = JSInterpreter("a = 1")
    assert interpreter.interpret_expression("a = 1", {}, True) == 1

def test_variable_access():
    interpreter = JSInterpreter("a")
    local_vars = {"a": 1}
    assert interpreter.interpret_expression("a", local_vars, True) == 1

def test_json_parsing():
    interpreter = JSInterpreter('"123"')
    assert interpreter.interpret_expression('"123"', {}, True) == "123"



def test_operator_addition():
    interpreter = JSInterpreter("1 + 1")
    assert interpreter.interpret_expression("1 + 1", {}, True) == 2

def test_operator_subtraction():
    interpreter = JSInterpreter("5 - 3")
    assert interpreter.interpret_expression("5 - 3", {}, True) == 2

def test_operator_multiplication():
    interpreter = JSInterpreter("2 * 3")
    assert interpreter.interpret_expression("2 * 3", {}, True) == 6

def test_operator_division():
    interpreter = JSInterpreter("6 / 3")
    assert interpreter.interpret_expression("6 / 3", {}, True) == 2

def test_operator_modulus():
    interpreter = JSInterpreter("7 % 3")
    assert interpreter.interpret_expression("7 % 3", {}, True) == 1

def test_operator_bitwise_and():
    interpreter = JSInterpreter("5 & 3")
    assert interpreter.interpret_expression("5 & 3", {}, True) == 1

def test_operator_bitwise_or():
    interpreter = JSInterpreter("5 | 3")
    assert interpreter.interpret_expression("5 | 3", {}, True) == 7

def test_operator_bitwise_xor():
    interpreter = JSInterpreter("5 ^ 3")
    assert interpreter.interpret_expression("5 ^ 3", {}, True) == 6

def test_operator_left_shift():
    interpreter = JSInterpreter("5 << 1")
    assert interpreter.interpret_expression("5 << 1", {}, True) == 10

def test_operator_right_shift():
    interpreter = JSInterpreter("5 >> 1")
    assert interpreter.interpret_expression("5 >> 1", {}, True) == 2


















































def test_operator_len_string_empty_string_space():
    interpreter = JSInterpreter("len('')")
