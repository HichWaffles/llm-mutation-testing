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
    assert interpreter.interpret_expression('a = 5', {}, True) == 5

def test_variable_access():
    interpreter = JSInterpreter('a')
    local_vars = {'a': 10}
    assert interpreter.interpret_expression('a', local_vars, True) == 10

def test_json_loads():
    interpreter = JSInterpreter('"hello"')
    assert interpreter.interpret_expression('"hello"', {}, True) == 'hello'

def test_member_access():
    interpreter = JSInterpreter('obj.prop')
    local_vars = {'obj': {'prop': 42}}
    assert interpreter.interpret_expression('obj.prop', local_vars, True) == 42


def test_array_length():
    interpreter = JSInterpreter('arr.length')
    local_vars = {'arr': [1, 2, 3]}
    assert interpreter.interpret_expression('arr.length', local_vars, True) == 3

def test_array_slice():
    interpreter = JSInterpreter('arr.slice(1)')
    local_vars = {'arr': [1, 2, 3]}
    assert interpreter.interpret_expression('arr.slice(1)', local_vars, True) == [2, 3]

def test_array_splice():
    interpreter = JSInterpreter('arr.splice(1, 1)')
    local_vars = {'arr': [1, 2, 3]}
    assert interpreter.interpret_expression('arr.splice(1, 1)', local_vars, True) == [2]

def test_array_reverse():
    interpreter = JSInterpreter('arr.reverse()')
    local_vars = {'arr': [1, 2, 3]}
    assert interpreter.interpret_expression('arr.reverse()', local_vars, True) == [3, 2, 1]


def test_array_index_access():
    interpreter = JSInterpreter('arr[1]')
    local_vars = {'arr': [1, 2, 3]}
    assert interpreter.interpret_expression('arr[1]', local_vars, True) == 2

def test_binary_operators():
    interpreter = JSInterpreter('2 + 3')
    assert interpreter.interpret_expression('2 + 3', {}, True) == 5

