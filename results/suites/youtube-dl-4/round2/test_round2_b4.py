import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    interpreter = JSInterpreter("")
    local_vars = {}
    result = interpreter.interpret_expression("", local_vars, True)
    assert result is None

def test_single_variable():
    interpreter = JSInterpreter("")
    local_vars = {"x": 5}
    result = interpreter.interpret_expression("x", local_vars, True)
    assert result == 5

def test_single_number():
    interpreter = JSInterpreter("")
    local_vars = {}
    result = interpreter.interpret_expression("123", local_vars, True)
    assert result == 123

def test_parentheses():
    interpreter = JSInterpreter("")
    local_vars = {}
    result = interpreter.interpret_expression("(1 + 2) * 3", local_vars, True)
    assert result == 9

def test_assignment():
    interpreter = JSInterpreter("")
    local_vars = {}
    result = interpreter.interpret_expression("x = 5", local_vars, True)
    assert result == 5
    assert local_vars["x"] == 5

def test_member_access():
    interpreter = JSInterpreter("")
    local_vars = {"obj": {"a": 1}}
    result = interpreter.interpret_expression("obj.a", local_vars, True)
    assert result == 1



