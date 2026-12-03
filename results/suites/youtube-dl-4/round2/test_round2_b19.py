import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    interpreter = JSInterpreter("")
    assert interpreter.interpret_expression("", {}, allow_recursion=1) is None

def test_parentheses_expression():
    interpreter = JSInterpreter("(1 + 2)")
    assert interpreter.interpret_expression("(1 + 2)", {}, allow_recursion=1) == 3

def test_variable_access():
    interpreter = JSInterpreter("x", {"x": 10})
    assert interpreter.interpret_expression("x", {"x": 10}, allow_recursion=1) == 10

def test_variable_assignment():
    interpreter = JSInterpreter("x = 20", {})
    assert interpreter.interpret_expression("x = 20", {}, allow_recursion=1) == 20

def test_member_access():
    interpreter = JSInterpreter("x.length", {"x": [10, 20]})
    assert interpreter.interpret_expression("x.length", {"x": [10, 20]}, allow_recursion=1) == 2



def test_function_call_error():
    interpreter = JSInterpreter("x(1, 2)", {"x": lambda a, b: a + b})
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x(1, 2, 3)", {"x": lambda a, b: a + b}, allow_recursion=1)

def test_array_access():
    interpreter = JSInterpreter("x[0]", {"x": [10, 20]})
    assert interpreter.interpret_expression("x[0]", {"x": [10, 20]}, allow_recursion=1) == 10



