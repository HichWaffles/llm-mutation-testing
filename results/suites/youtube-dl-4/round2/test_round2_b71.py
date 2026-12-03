import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    interpreter = JSInterpreter("")
    assert interpreter.interpret_expression("", {}, True) is None

def test_parentheses_expression():
    interpreter = JSInterpreter("(1 + 2)")
    assert interpreter.interpret_expression("(1 + 2)", {}, True) == 3

def test_assignment_operator():
    interpreter = JSInterpreter("a = 5")
    local_vars = {}
    assert interpreter.interpret_expression("a = 5", local_vars, True) == 5
    assert local_vars['a'] == 5

def test_variable_access():
    interpreter = JSInterpreter("a")
    local_vars = {'a': 10}
    assert interpreter.interpret_expression("a", local_vars, True) == 10

def test_json_loads():
    interpreter = JSInterpreter('"hello"')
    assert interpreter.interpret_expression('"hello"', {}, True) == "hello"

def test_member_access():
    interpreter = JSInterpreter("obj.length")
    local_vars = {'obj': [1, 2, 3]}
    assert interpreter.interpret_expression("obj.length", local_vars, True) == 3


def test_array_access():
    interpreter = JSInterpreter("arr[0]")
    local_vars = {'arr': [1, 2, 3]}
    assert interpreter.interpret_expression("arr[0]", local_vars, True) == 1

def test_operator_addition():
    interpreter = JSInterpreter("1 + 2")
    assert interpreter.interpret_expression("1 + 2", {}, True) == 3

def test_operator_multiplication():
    interpreter = JSInterpreter("3 * 4")
    assert interpreter.interpret_expression("3 * 4", {}, True) == 12

def test_operator_subtraction():
    interpreter = JSInterpreter("10 - 3")
    assert interpreter.interpret_expression("10 - 3", {}, True) == 7

def test_operator_division():
    interpreter = JSInterpreter("10 / 2")
    assert interpreter.interpret_expression("10 / 2", {}, True) == 5.0

def test_operator_modulus():
    interpreter = JSInterpreter("10 % 3")
    assert interpreter.interpret_expression("10 % 3", {}, True) == 1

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






def test_function_call_with_nonexistent_function():
    interpreter = JSInterpreter("nonexistent()")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("nonexistent()", {}, True)

def test_function_call_with_invalid_arguments():
    interpreter = JSInterpreter("str.split('a', 'b')")
    local_vars = {'str': 'a,b,c'}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("str.split('a', 'b')", local_vars, True)


def test_function_call_with_invalid_operator():
    interpreter = JSInterpreter("1 + '2'")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("1 + '2'", {}, True)


def test_function_call_with_invalid_operator_value():
    interpreter = JSInterpreter("1 + 'a'")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("1 + 'a'", {}, True)

def test_function_call_with_invalid_operator_result():
    interpreter = JSInterpreter("1 + 2 + 'a'")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("1 + 2 + 'a'", {}, True)

def test_function_call_with_invalid_operator_result_type():
    interpreter = JSInterpreter("1 + 2 + None")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("1 + 2 + None", {}, True)

def test_function_call_with_invalid_operator_result_value():
    interpreter = JSInterpreter("1 + 2 + 'a'")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("1 + 2 + 'a'", {}, True)

def test_function_call_with_invalid_operator_result_type_value():
    interpreter = JSInterpreter("1 + 2 + None")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("1 + 2 + None", {}, True)

def test_function_call_with_invalid_operator_result_type_value_type():
    interpreter = JSInterpreter("1 + 2 + None")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("1 + 2 + None", {}, True)

def test_function_call_with_invalid_operator_result_type_value_type_value():
    interpreter = JSInterpreter("1 + 2 + None")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("1 + 2 + None", {}, True)

def test_function_call_with_invalid_operator_result_type_value_type_value_type():
    interpreter = JSInterpreter("1 + 2 + None")
