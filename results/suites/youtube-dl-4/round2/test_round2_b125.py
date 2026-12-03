import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    interpreter = JSInterpreter("")
    assert interpreter.interpret_expression("", {}, allow_recursion=True) is None

def test_parentheses_expression():
    interpreter = JSInterpreter("(1 + 2)")
    assert interpreter.interpret_expression("(1 + 2)", {}, allow_recursion=True) == 3

def test_assignment_operator():
    interpreter = JSInterpreter("a = 5")
    local_vars = {}
    assert interpreter.interpret_expression("a = 5", local_vars, allow_recursion=True) == 5
    assert local_vars['a'] == 5

def test_member_access():
    interpreter = JSInterpreter("obj.length")
    local_vars = {'obj': [1, 2, 3]}
    assert interpreter.interpret_expression("obj.length", local_vars, allow_recursion=True) == 3


def test_array_access():
    interpreter = JSInterpreter("arr[0]")
    local_vars = {'arr': [1, 2, 3]}
    assert interpreter.interpret_expression("arr[0]", local_vars, allow_recursion=True) == 1

def test_operator():
    interpreter = JSInterpreter("1 + 2")
    assert interpreter.interpret_expression("1 + 2", {}, allow_recursion=True) == 3

def test_unsupported_expression():
    with pytest.raises(ExtractorError):
        interpreter = JSInterpreter("unknown_function()")
        interpreter.interpret_expression("unknown_function()", {}, allow_recursion=True)











def test_mutant_M214():
    interpreter = JSInterpreter("obj.splice(1, 1, 4, 5, 6, 7, 8, 9, 10, 11)")
