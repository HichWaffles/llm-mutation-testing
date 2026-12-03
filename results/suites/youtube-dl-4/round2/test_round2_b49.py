import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('', {}, True) is None

def test_parentheses_simple():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('(1 + 2)', {}, True) == 3

def test_parentheses_nested():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('((1 + 2) * 3)', {}, True) == 9

def test_parentheses_invalid():
    interpreter = JSInterpreter('')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(1 + 2', {}, True)

def test_assignment_simple():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('x = 5', {'x': 0}, True) == 5
    assert interpreter.interpret_expression('x', {'x': 5}, True) == 5

def test_assignment_with_index():
    interpreter = JSInterpreter('')
    local_vars = {'arr': [0, 0, 0]}
    assert interpreter.interpret_expression('arr[1] = 10', local_vars, True) == 10
    assert interpreter.interpret_expression('arr[1]', local_vars, True) == 10


def test_variable_access():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('x', {'x': 5}, True) == 5


def test_member_access():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('obj.length', {'obj': [1, 2, 3]}, True) == 3



def test_function_call_invalid():
    interpreter = JSInterpreter('')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('Math.max(1', {}, True)


