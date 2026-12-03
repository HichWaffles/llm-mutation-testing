import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    interpreter = JSInterpreter("")
    assert interpreter.interpret_expression("", {}, True) is None

def test_parentheses_expression():
    interpreter = JSInterpreter("(1 + 2)")
    assert interpreter.interpret_expression("(1 + 2)", {}, True) == 3

def test_assignment_operator():
    interpreter = JSInterpreter("a = 5")
    assert interpreter.interpret_expression("a = 5", {}, True) == 5

def test_variable_access():
    interpreter = JSInterpreter("a")
    local_vars = {"a": 10}
    assert interpreter.interpret_expression("a", local_vars, True) == 10

def test_member_access():
    interpreter = JSInterpreter("obj.length")
    local_vars = {"obj": [1, 2, 3]}
    assert interpreter.interpret_expression("obj.length", local_vars, True) == 3












