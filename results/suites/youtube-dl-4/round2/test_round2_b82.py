import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_interpret_expression_empty_string():
    interpreter = JSInterpreter("")
    assert interpreter.interpret_expression("", {}, allow_recursion=True) is None

def test_interpret_expression_parentheses():
    interpreter = JSInterpreter("(1 + 2)")
    assert interpreter.interpret_expression("(1 + 2)", {}, allow_recursion=True) == 3

def test_interpret_expression_assignment():
    interpreter = JSInterpreter("a = 5")
    local_vars = {}
    assert interpreter.interpret_expression("a = 5", local_vars, allow_recursion=True) == 5
    assert local_vars['a'] == 5

def test_interpret_expression_variable_access():
    interpreter = JSInterpreter("a")
    local_vars = {'a': 10}
    assert interpreter.interpret_expression("a", local_vars, allow_recursion=True) == 10

def test_interpret_expression_json_loads():
    interpreter = JSInterpreter('"hello"')
    assert interpreter.interpret_expression('"hello"', {}, allow_recursion=True) == "hello"

def test_interpret_expression_member_access():
    interpreter = JSInterpreter("obj.length")
    local_vars = {'obj': [1, 2, 3]}
    assert interpreter.interpret_expression("obj.length", local_vars, allow_recursion=True) == 3


def test_interpret_expression_index_access():
    interpreter = JSInterpreter("obj[0]")
    local_vars = {'obj': [1, 2, 3]}
    assert interpreter.interpret_expression("obj[0]", local_vars, allow_recursion=True) == 1

def test_interpret_expression_operator():
    interpreter = JSInterpreter("1 + 2")
    assert interpreter.interpret_expression("1 + 2", {}, allow_recursion=True) == 3


