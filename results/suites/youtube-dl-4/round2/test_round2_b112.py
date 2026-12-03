import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('', {}, True) is None

def test_parentheses_expression():
    interpreter = JSInterpreter('(1 + 2)')
    assert interpreter.interpret_expression('(1 + 2)', {}, True) == 3

def test_assignment_operator():
    interpreter = JSInterpreter('a = 5')
    local_vars = {}
    assert interpreter.interpret_expression('a = 5', local_vars, True) == 5
    assert local_vars['a'] == 5

def test_member_access():
    interpreter = JSInterpreter('obj.length')
    local_vars = {'obj': [1, 2, 3]}
    assert interpreter.interpret_expression('obj.length', local_vars, True) == 3

def test_function_call():
    interpreter = JSInterpreter('obj.reverse()')
    local_vars = {'obj': [1, 2, 3]}
    interpreter.interpret_expression('obj.reverse()', local_vars, True)
    assert local_vars['obj'] == [3, 2, 1]

def test_index_access():
    interpreter = JSInterpreter('arr[0]')
    local_vars = {'arr': [1, 2, 3]}
    assert interpreter.interpret_expression('arr[0]', local_vars, True) == 1

def test_addition():
    interpreter = JSInterpreter('1 + 2')
    assert interpreter.interpret_expression('1 + 2', {}, True) == 3

def test_subtraction():
    interpreter = JSInterpreter('5 - 3')
    assert interpreter.interpret_expression('5 - 3', {}, True) == 2

def test_multiplication():
    interpreter = JSInterpreter('2 * 3')
    assert interpreter.interpret_expression('2 * 3', {}, True) == 6

def test_division():
    interpreter = JSInterpreter('6 / 2')
    assert interpreter.interpret_expression('6 / 2', {}, True) == 3.0

def test_modulus():
    interpreter = JSInterpreter('7 % 3')
    assert interpreter.interpret_expression('7 % 3', {}, True) == 1

def test_json_loads():
    interpreter = JSInterpreter('"hello"')
    assert interpreter.interpret_expression('"hello"', {}, True) == 'hello'

def test_variable_access():
    interpreter = JSInterpreter('x')
    local_vars = {'x': 10}
    assert interpreter.interpret_expression('x', local_vars, True) == 10


def test_split_method():
    interpreter = JSInterpreter('str.split("")')
    local_vars = {'str': 'abc'}
    assert interpreter.interpret_expression('str.split("")', local_vars, True) == ['a', 'b', 'c']


def test_reverse_method():
    interpreter = JSInterpreter('arr.reverse()')
    local_vars = {'arr': [1, 2, 3]}
    interpreter.interpret_expression('arr.reverse()', local_vars, True)
    assert local_vars['arr'] == [3, 2, 1]

def test_slice_method():
    interpreter = JSInterpreter('arr.slice(1)')
    local_vars = {'arr': [1, 2, 3]}
    assert interpreter.interpret_expression('arr.slice(1)', local_vars, True) == [2, 3]

def test_splice_method():
    interpreter = JSInterpreter('arr.splice(1, 1)')
    local_vars = {'arr': [1, 2, 3]}
    interpreter.interpret_expression('arr.splice(1, 1)', local_vars, True)
    assert local_vars['arr'] == [1, 3]


