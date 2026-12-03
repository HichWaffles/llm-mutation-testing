import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_mutant_M153():
    interpreter = JSInterpreter("x = 10")
    local_vars = {}
    allow_recursion = 2
    result = interpreter.interpret_expression("x = 20", local_vars, allow_recursion)
    assert result == 20
    assert local_vars['x'] == 20

def test_mutant_M153_with_odd_allow_recursion():
    interpreter = JSInterpreter("x = 10")
    local_vars = {}
    allow_recursion = 1
    result = interpreter.interpret_expression("x = 20", local_vars, allow_recursion)
    assert result == 20
    assert local_vars['x'] == 20
