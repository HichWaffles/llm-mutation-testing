import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    interpreter = JSInterpreter("")
    assert interpreter.interpret_expression("", {}, True) is None

def test_parentheses():
    interpreter = JSInterpreter("(1 + 2)")
    assert interpreter.interpret_expression("(1 + 2)", {}, True) == 3

def test_assignment():
    interpreter = JSInterpreter("a = 5")
    local_vars = {}
    assert interpreter.interpret_expression("a = 5", local_vars, True) == 5
    assert local_vars['a'] == 5

def test_variable_access():
    interpreter = JSInterpreter("a")
    local_vars = {'a': 10}
    assert interpreter.interpret_expression("a", local_vars, True) == 10

def test_member_access():
    interpreter = JSInterpreter("obj.length")
    local_vars = {'obj': [1, 2, 3]}
    assert interpreter.interpret_expression("obj.length", local_vars, True) == 3




def test_reverse():
    interpreter = JSInterpreter("list.reverse()")
    local_vars = {'list': [1, 2, 3]}
    interpreter.interpret_expression("list.reverse()", local_vars, True)
    assert local_vars['list'] == [3, 2, 1]


def test_index_access():
    interpreter = JSInterpreter("list[0]")
    local_vars = {'list': [1, 2, 3]}
    assert interpreter.interpret_expression("list[0]", local_vars, True) == 1

def test_addition():
    interpreter = JSInterpreter("1 + 2")
    assert interpreter.interpret_expression("1 + 2", {}, True) == 3

def test_subtraction():
    interpreter = JSInterpreter("5 - 3")
    assert interpreter.interpret_expression("5 - 3", {}, True) == 2

def test_multiplication():
    interpreter = JSInterpreter("2 * 3")
    assert interpreter.interpret_expression("2 * 3", {}, True) == 6

def test_division():
    interpreter = JSInterpreter("6 / 3")
    assert interpreter.interpret_expression("6 / 3", {}, True) == 2.0

def test_modulus():
    interpreter = JSInterpreter("7 % 3")
    assert interpreter.interpret_expression("7 % 3", {}, True) == 1

def test_bitwise_and():
    interpreter = JSInterpreter("5 & 3")
    assert interpreter.interpret_expression("5 & 3", {}, True) == 1

def test_bitwise_or():
    interpreter = JSInterpreter("5 | 3")
    assert interpreter.interpret_expression("5 | 3", {}, True) == 7

def test_bitwise_xor():
    interpreter = JSInterpreter("5 ^ 3")
    assert interpreter.interpret_expression("5 ^ 3", {}, True) == 6

def test_bitwise_left_shift():
    interpreter = JSInterpreter("5 << 1")
    assert interpreter.interpret_expression("5 << 1", {}, True) == 10

def test_bitwise_right_shift():
    interpreter = JSInterpreter("5 >> 1")
    assert interpreter.interpret_expression("5 >> 1", {}, True) == 2




