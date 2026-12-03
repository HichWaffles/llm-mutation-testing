import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('', {}, allow_recursion=1) is None

def test_parentheses_simple():
    interpreter = JSInterpreter('(1 + 2)')
    assert interpreter.interpret_expression('(1 + 2)', {}, allow_recursion=1) == 3

def test_parentheses_nested():
    interpreter = JSInterpreter('((1 + 2) * 3)')
    assert interpreter.interpret_expression('((1 + 2) * 3)', {}, allow_recursion=1) == 9

def test_parentheses_invalid():
    interpreter = JSInterpreter('(1 + 2')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(1 + 2', {}, allow_recursion=1)

def test_assignment_simple():
    interpreter = JSInterpreter('x = 1')
    assert interpreter.interpret_expression('x = 1', {'x': 0}, allow_recursion=1) == 1

def test_assignment_with_index():
    interpreter = JSInterpreter('x[0] = 1')
    assert interpreter.interpret_expression('x[0] = 1', {'x': [0, 0]}, allow_recursion=1) == 1


def test_variable_access():
    interpreter = JSInterpreter('x')
    assert interpreter.interpret_expression('x', {'x': 42}, allow_recursion=1) == 42


def test_number():
    interpreter = JSInterpreter('42')
    assert interpreter.interpret_expression('42', {}, allow_recursion=1) == 42

def test_member_access():
    interpreter = JSInterpreter('x.length')
    assert interpreter.interpret_expression('x.length', {'x': [1, 2, 3]}, allow_recursion=1) == 3



def test_function_call_invalid():
    interpreter = JSInterpreter('x(1, 2)')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('x(1, 2)', {'x': 42}, allow_recursion=1)

def test_member_function_call():
    interpreter = JSInterpreter('x.split("")')
    assert interpreter.interpret_expression('x.split("")', {'x': 'abc'}, allow_recursion=1) == ['a', 'b', 'c']


def test_member_function_call_with_args():
    interpreter = JSInterpreter('x.join("")')
    assert interpreter.interpret_expression('x.join("")', {'x': ['a', 'b', 'c']}, allow_recursion=1) == 'abc'


def test_member_function_call_with_no_args():
    interpreter = JSInterpreter('x.reverse()')
    assert interpreter.interpret_expression('x.reverse()', {'x': [1, 2, 3]}, allow_recursion=1) == [3, 2, 1]


def test_member_function_call_with_index():
    interpreter = JSInterpreter('x.slice(1)')
    assert interpreter.interpret_expression('x.slice(1)', {'x': [1, 2, 3]}, allow_recursion=1) == [2, 3]


def test_member_function_call_with_index_and_count():
    interpreter = JSInterpreter('x.splice(1, 1)')
    assert interpreter.interpret_expression('x.splice(1, 1)', {'x': [1, 2, 3]}, allow_recursion=1) == [2]






def test_member_function_call_with_index_and_count_and_args_and_no_return_and_no_args():
    interpreter = JSInterpreter('x.splice(1, 1)')
    assert interpreter.interpret_expression('x.splice(1, 1)', {'x': [1, 2, 3]}, allow_recursion=1) == [2]


def test_member_function_call_with_index_and_count_and_args_and_no_return_and_no_args_and_no_index():
    interpreter = JSInterpreter('x.splice(1)')
