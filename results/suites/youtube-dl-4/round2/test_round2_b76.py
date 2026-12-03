import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    interpreter = JSInterpreter("")
    assert interpreter.interpret_expression("", {}, True) is None

def test_parentheses():
    interpreter = JSInterpreter("(1 + 2)")
    assert interpreter.interpret_expression("(1 + 2)", {}, True) == 3

def test_assignment():
    interpreter = JSInterpreter("x = 5")
    local_vars = {}
    assert interpreter.interpret_expression("x = 5", local_vars, True) == 5
    assert local_vars["x"] == 5

def test_variable_access():
    interpreter = JSInterpreter("x")
    local_vars = {"x": 10}
    assert interpreter.interpret_expression("x", local_vars, True) == 10

def test_json_loads():
    interpreter = JSInterpreter('"hello"')
    assert interpreter.interpret_expression('"hello"', {}, True) == "hello"

def test_member_access():
    interpreter = JSInterpreter("obj.length")
    local_vars = {"obj": [1, 2, 3]}
    assert interpreter.interpret_expression("obj.length", local_vars, True) == 3


def test_array_access():
    interpreter = JSInterpreter("arr[0]")
    local_vars = {"arr": [1, 2, 3]}
    assert interpreter.interpret_expression("arr[0]", local_vars, True) == 1

def test_operator():
    interpreter = JSInterpreter("1 + 2")
    assert interpreter.interpret_expression("1 + 2", {}, True) == 3


