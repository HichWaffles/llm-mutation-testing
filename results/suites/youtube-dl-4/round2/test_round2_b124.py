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



def test_json_loads():
    interpreter = JSInterpreter('"hello"')
    assert interpreter.interpret_expression('"hello"', {}, allow_recursion=True) == 'hello'

def test_variable_access():
    interpreter = JSInterpreter("x")
    local_vars = {'x': 10}
    assert interpreter.interpret_expression("x", local_vars, allow_recursion=True) == 10



def test_reverse_method():
    interpreter = JSInterpreter("list.reverse()")
    local_vars = {'list': [1, 2, 3]}
    interpreter.interpret_expression("list.reverse()", local_vars, allow_recursion=True)
    assert local_vars['list'] == [3, 2, 1]


def test_add_operator():
    interpreter = JSInterpreter("1 + 2")
    assert interpreter.interpret_expression("1 + 2", {}, allow_recursion=True) == 3

def test_sub_operator():
    interpreter = JSInterpreter("5 - 3")
    assert interpreter.interpret_expression("5 - 3", {}, allow_recursion=True) == 2

def test_mul_operator():
    interpreter = JSInterpreter("2 * 3")
    assert interpreter.interpret_expression("2 * 3", {}, allow_recursion=True) == 6

def test_div_operator():
    interpreter = JSInterpreter("6 / 3")
    assert interpreter.interpret_expression("6 / 3", {}, allow_recursion=True) == 2.0

def test_mod_operator():
    interpreter = JSInterpreter("7 % 3")
    assert interpreter.interpret_expression("7 % 3", {}, allow_recursion=True) == 1





def test_return_statement():
    interpreter = JSInterpreter("return 42")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("return 42", {}, allow_recursion=True)



