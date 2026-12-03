import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('', {}, True) is None

def test_parentheses():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('(1 + 2)', {}, True) == 3

def test_assignment():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('x = 5', {'x': 0}, True) == 5
    assert interpreter.interpret_expression('x[0] = 10', {'x': [0, 0]}, True) == 10

def test_variable_access():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('x', {'x': 42}, True) == 42

def test_member_access():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('x.length', {'x': [1, 2, 3]}, True) == 3


