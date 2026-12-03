import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    interpreter = JSInterpreter("")
    assert interpreter.interpret_expression("", {}, True) is None


def test_single_number():
    interpreter = JSInterpreter("42")
    assert interpreter.interpret_expression("42", {}, True) == 42

def test_parentheses():
    interpreter = JSInterpreter("(42)")
    assert interpreter.interpret_expression("(42)", {}, True) == 42

def test_addition():
    interpreter = JSInterpreter("1 + 2")
    assert interpreter.interpret_expression("1 + 2", {}, True) == 3

def test_subtraction():
    interpreter = JSInterpreter("5 - 3")
    assert interpreter.interpret_expression("5 - 3", {}, True) == 2

def test_multiplication():
    interpreter = JSInterpreter("4 * 3")
    assert interpreter.interpret_expression("4 * 3", {}, True) == 12

def test_division():
    interpreter = JSInterpreter("10 / 2")
    assert interpreter.interpret_expression("10 / 2", {}, True) == 5.0



def test_function_call():
    interpreter = JSInterpreter("func()")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("func()", {}, True)



def test_json_loads_list():
    interpreter = JSInterpreter('[1, 2, 3]')
    assert interpreter.interpret_expression('[1, 2, 3]', {}, True) == [1, 2, 3]

def test_json_loads_dict():
    interpreter = JSInterpreter('{"key": "value"}')
    assert interpreter.interpret_expression('{"key": "value"}', {}, True) == {"key": "value"}

def test_json_loads_nested():
    interpreter = JSInterpreter('{"key": [1, 2, 3]}')
    assert interpreter.interpret_expression('{"key": [1, 2, 3]}', {}, True) == {"key": [1, 2, 3]}

