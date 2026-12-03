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






def test_mutant_M51():
    interpreter = JSInterpreter("obj['splice'](1, 2)")
    local_vars = {'obj': [1, 2, 3]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['splice'](1, 2)", local_vars, allow_recursion=True)
