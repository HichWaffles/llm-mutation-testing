import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('', {}, True) is None

def test_parentheses():
    interpreter = JSInterpreter('(1 + 1)')
    assert interpreter.interpret_expression('(1 + 1)', {}, True) == 2

def test_assignment():
    interpreter = JSInterpreter('a = 1')
    assert interpreter.interpret_expression('a = 1', {}, True) == 1

def test_variable_access():
    interpreter = JSInterpreter('a')
    local_vars = {'a': 1}
    assert interpreter.interpret_expression('a', local_vars, True) == 1


def test_member_access():
    interpreter = JSInterpreter('obj.length')
    local_vars = {'obj': [1, 2, 3]}
    assert interpreter.interpret_expression('obj.length', local_vars, True) == 3


def test_index_access():
    interpreter = JSInterpreter('arr[0]')
    local_vars = {'arr': [1, 2, 3]}
    assert interpreter.interpret_expression('arr[0]', local_vars, True) == 1

def test_operator_addition():
    interpreter = JSInterpreter('1 + 1')
    assert interpreter.interpret_expression('1 + 1', {}, True) == 2

def test_operator_subtraction():
    interpreter = JSInterpreter('2 - 1')
    assert interpreter.interpret_expression('2 - 1', {}, True) == 1

def test_operator_multiplication():
    interpreter = JSInterpreter('2 * 3')
    assert interpreter.interpret_expression('2 * 3', {}, True) == 6

def test_operator_division():
    interpreter = JSInterpreter('6 / 3')
    assert interpreter.interpret_expression('6 / 3', {}, True) == 2

def test_operator_modulus():
    interpreter = JSInterpreter('7 % 3')
    assert interpreter.interpret_expression('7 % 3', {}, True) == 1

def test_operator_bitwise_and():
    interpreter = JSInterpreter('5 & 3')
    assert interpreter.interpret_expression('5 & 3', {}, True) == 1

def test_operator_bitwise_or():
    interpreter = JSInterpreter('5 | 3')
    assert interpreter.interpret_expression('5 | 3', {}, True) == 7

def test_operator_bitwise_xor():
    interpreter = JSInterpreter('5 ^ 3')
    assert interpreter.interpret_expression('5 ^ 3', {}, True) == 6

def test_operator_bitwise_left_shift():
    interpreter = JSInterpreter('5 << 1')
    assert interpreter.interpret_expression('5 << 1', {}, True) == 10

def test_operator_bitwise_right_shift():
    interpreter = JSInterpreter('5 >> 1')
    assert interpreter.interpret_expression('5 >> 1', {}, True) == 2

def test_operator_concatenation():
    interpreter = JSInterpreter('"hello" + " world"')
    assert interpreter.interpret_expression('"hello" + " world"', {}, True) == 'hello world'

def test_operator_concatenation_with_variable():
    interpreter = JSInterpreter('"hello" + name')
    local_vars = {'name': ' world'}
    assert interpreter.interpret_expression('"hello" + name', local_vars, True) == 'hello world'



def test_operator_concatenation_with_empty_string():
    interpreter = JSInterpreter('"hello" + ""')
    assert interpreter.interpret_expression('"hello" + ""', {}, True) == 'hello'

def test_operator_concatenation_with_space():
    interpreter = JSInterpreter('"hello" + " "')
    assert interpreter.interpret_expression('"hello" + " "', {}, True) == 'hello '

def test_operator_concatenation_with_newline():
    interpreter = JSInterpreter('"hello" + "\\n"')
    assert interpreter.interpret_expression('"hello" + "\\n"', {}, True) == 'hello\n'

def test_operator_concatenation_with_tab():
    interpreter = JSInterpreter('"hello" + "\\t"')
    assert interpreter.interpret_expression('"hello" + "\\t"', {}, True) == 'hello\t'


def test_operator_concatenation_with_single_quote():
    interpreter = JSInterpreter('"hello" + "\'"')
    assert interpreter.interpret_expression('"hello" + "\'"', {}, True) == 'hello\''


def test_operator_concatenation_with_escaped_double_quote():
    interpreter = JSInterpreter('"hello" + "\\\""')
    assert interpreter.interpret_expression('"hello" + "\\\""', {}, True) == 'hello"'


def test_operator_concatenation_with_escaped_backslash():
    interpreter = JSInterpreter('"hello" + "\\\\"')
    assert interpreter.interpret_expression('"hello" + "\\\\"', {}, True) == 'hello\\'

def test_operator_concatenation_with_escaped_newline():
    interpreter = JSInterpreter('"hello" + "\\n"')
    assert interpreter.interpret_expression('"hello" + "\\n"', {}, True) == 'hello\n'

def test_operator_concatenation_with_escaped_tab():
    interpreter = JSInterpreter('"hello" + "\\t"')
    assert interpreter.interpret_expression('"hello" + "\\t"', {}, True) == 'hello\t'

def test_operator_concatenation_with_escaped_formfeed():
    interpreter = JSInterpreter('"hello" + "\\f"')
    assert interpreter.interpret_expression('"hello" + "\\f"', {}, True) == 'hello\f'

def test_operator_concatenation_with_escaped_carriage_return():
    interpreter = JSInterpreter('"hello" + "\\r"')
    assert interpreter.interpret_expression('"hello" + "\\r"', {}, True) == 'hello\r'
