import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_assignment():
    interpreter = JSInterpreter("")
    local_vars = {}
    assert interpreter.interpret_expression("a = 42", local_vars, True) == 42
    assert local_vars['a'] == 42
















def test_parentheses_with_valid_function_call_and_object_method():
    interpreter = JSInterpreter("")
    local_vars = {'arr': [1, 2, 3]}
    result = interpreter.interpret_expression("(arr.length)", local_vars, True)
    assert result == 3
