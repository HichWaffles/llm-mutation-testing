import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    interpreter = JSInterpreter("")
    assert interpreter.interpret_expression("", {}, allow_recursion=1) is None

def test_parentheses_expression():
    interpreter = JSInterpreter("(1 + 2)")
    assert interpreter.interpret_expression("(1 + 2)", {}, allow_recursion=1) == 3

def test_variable_access():
    interpreter = JSInterpreter("a", {"a": 10})
    assert interpreter.interpret_expression("a", {"a": 10}, allow_recursion=1) == 10

def test_variable_assignment():
    interpreter = JSInterpreter("a = 20", {"a": 10})
    assert interpreter.interpret_expression("a = 20", {"a": 10}, allow_recursion=1) == 20
    assert interpreter.interpret_expression("a", {"a": 20}, allow_recursion=1) == 20


def test_member_access_with_index():
    interpreter = JSInterpreter("arr[1]", {"arr": [10, 20]})
    assert interpreter.interpret_expression("arr[1]", {"arr": [10, 20]}, allow_recursion=1) == 20




