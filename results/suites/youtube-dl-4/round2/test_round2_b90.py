import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    js = JSInterpreter('')
    assert js.interpret_expression('', {}, True) is None

def test_parentheses_expression():
    js = JSInterpreter('var x = 1; (x + 1)')
    assert js.interpret_expression('(x + 1)', {'x': 1}, True) == 2

def test_assignment_operator():
    js = JSInterpreter('var x = 1; x = 2')
    assert js.interpret_expression('x = 2', {'x': 1}, True) == 2
    assert js.interpret_expression('x', {'x': 2}, True) == 2

def test_number_expression():
    js = JSInterpreter('42')
    assert js.interpret_expression('42', {}, True) == 42

def test_variable_expression():
    js = JSInterpreter('var x = 1; x')
    assert js.interpret_expression('x', {'x': 1}, True) == 1

def test_json_expression():
    js = JSInterpreter('{"key": "value"}')
    assert js.interpret_expression('{"key": "value"}', {}, True) == {"key": "value"}

def test_member_access():
    js = JSInterpreter('var obj = {key: "value"}; obj.key')
    assert js.interpret_expression('obj.key', {'obj': {'key': 'value'}}, True) == 'value'


def test_slice():
    js = JSInterpreter('var arr = [1, 2, 3]; arr.slice(1)')
    assert js.interpret_expression('arr.slice(1)', {'arr': [1, 2, 3]}, True) == [2, 3]

def test_splice():
    js = JSInterpreter('var arr = [1, 2, 3]; arr.splice(1, 1)')
    assert js.interpret_expression('arr.splice(1, 1)', {'arr': [1, 2, 3]}, True) == [2]
    assert js.interpret_expression('arr', {'arr': [1, 3]}, True) == [1, 3]


def test_operator_expression():
    js = JSInterpreter('1 + 2')
    assert js.interpret_expression('1 + 2', {}, True) == 3


def test_member_access_with_method():
    js = JSInterpreter('var str = "hello"; str.split("")')
    assert js.interpret_expression('str.split("")', {'str': "hello"}, True) == ['h', 'e', 'l', 'l', 'o']

def test_member_access_with_method_and_args():
    js = JSInterpreter('var str = "hello"; str.join("-")')
    assert js.interpret_expression('str.join("-")', {'str': "hello"}, True) == 'h-e-l-l-o'


def test_member_access_with_method_and_empty_args():
    js = JSInterpreter('var str = "hello"; str.split("")')
    assert js.interpret_expression('str.split("")', {'str': "hello"}, True) == ['h', 'e', 'l', 'l', 'o']


def test_member_access_with_method_and_multiple_args():
    js = JSInterpreter('var arr = [1, 2, 3]; arr.splice(1, 1)')
    assert js.interpret_expression('arr.splice(1, 1)', {'arr': [1, 2, 3]}, True) == [2]
    assert js.interpret_expression('arr', {'arr': [1, 3]}, True) == [1, 3]


def test_member_access_with_method_and_empty_args():
    js = JSInterpreter('var str = "hello"; str.split("")')
    assert js.interpret_expression('str.split("")', {'str': "hello"}, True) == ['h', 'e', 'l', 'l', 'o']


def test_member_access_with_method_and_multiple_args():
    js = JSInterpreter('var arr = [1, 2, 3]; arr.splice(1, 1)')
    assert js.interpret_expression('arr.splice(1, 1)', {'arr': [1, 2, 3]}, True) == [2]
    assert js.interpret_expression('arr', {'arr': [1, 3]}, True) == [1, 3]


def test_member_access_with_method_and_empty_args():
    js = JSInterpreter('var str = "hello"; str.split("")')
