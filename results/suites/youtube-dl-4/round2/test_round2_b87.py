import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('', {}, allow_recursion=True) is None


def test_parentheses_single_value():
    interpreter = JSInterpreter('(42)')
    assert interpreter.interpret_expression('(42)', {}, allow_recursion=True) == 42

def test_parentheses_nested():
    interpreter = JSInterpreter('((42))')
    assert interpreter.interpret_expression('((42))', {}, allow_recursion=True) == 42

def test_parentheses_with_space():
    interpreter = JSInterpreter('( 42 )')
    assert interpreter.interpret_expression('( 42 )', {}, allow_recursion=True) == 42

def test_parentheses_with_expression():
    interpreter = JSInterpreter('(42 + 2)')
    assert interpreter.interpret_expression('(42 + 2)', {}, allow_recursion=True) == 44

def test_parentheses_with_variable():
    interpreter = JSInterpreter('(x)', {'x': 42})
    assert interpreter.interpret_expression('(x)', {'x': 42}, allow_recursion=True) == 42


def test_parentheses_with_member_access():
    interpreter = JSInterpreter('(obj.length)', {'obj': [1, 2, 3]})
    assert interpreter.interpret_expression('(obj.length)', {'obj': [1, 2, 3]}, allow_recursion=True) == 3










