import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    js = JSInterpreter('')
    assert js.interpret_expression('', {}, True) is None

def test_parentheses_expression():
    js = JSInterpreter('(1 + 2)')
    assert js.interpret_expression('(1 + 2)', {}, True) == 3

def test_assignment_operator():
    js = JSInterpreter('var x = 1; x += 2')
    assert js.interpret_expression('x += 2', {'x': 1}, True) == 3

def test_member_access():
    js = JSInterpreter('var obj = {a: 1}; obj.a')
    assert js.interpret_expression('obj.a', {'obj': {'a': 1}}, True) == 1


def test_slice():
    js = JSInterpreter('var arr = [1, 2, 3]; arr.slice(1)')
    assert js.interpret_expression('arr.slice(1)', {'arr': [1, 2, 3]}, True) == [2, 3]

def test_splice():
    js = JSInterpreter('var arr = [1, 2, 3]; arr.splice(1, 1)')
    assert js.interpret_expression('arr.splice(1, 1)', {'arr': [1, 2, 3]}, True) == [2]

def test_json_loads():
    js = JSInterpreter('{"a": 1}')
    assert js.interpret_expression('{"a": 1}', {}, True) == {'a': 1}

def test_variable_access():
    js = JSInterpreter('var x = 1; x')
    assert js.interpret_expression('x', {'x': 1}, True) == 1


