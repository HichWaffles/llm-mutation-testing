import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('', {}, True) is None


def test_parentheses_expression():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('(1 + 2)', {}, True) == 3

def test_parentheses_expression_with_le():
    interpreter = JSInterpreter('')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(1 + 2', {}, True)

def test_assignment_expression():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('a = 1', {'a': None}, True) == 1


def test_variable_expression():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('a', {'a': 1}, True) == 1


def test_member_access_expression():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('obj.length', {'obj': [1, 2, 3]}, True) == 3



def test_function_call_expression_with_le():
    interpreter = JSInterpreter('')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('Math.max(1, 2', {}, True)

def test_operator_expression():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('1 + 2', {}, True) == 3


def test_array_access_expression():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('arr[0]', {'arr': [1, 2, 3]}, True) == 1


def test_string_expression():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('"hello"', {}, True) == 'hello'


def test_number_expression():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('42', {}, True) == 42


def test_boolean_expression():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('true', {}, True) is True







