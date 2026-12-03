import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_empty_expression():
    interpreter = JSInterpreter("")
    result = interpreter.interpret_expression("", {}, True)
    assert result is None




def test_variable_access():
    interpreter = JSInterpreter("")
    local_vars = {"x": 5}
    result = interpreter.interpret_expression("x", local_vars, True)
    assert result == 5


def test_json_string_literal():
    interpreter = JSInterpreter("")
    result = interpreter.interpret_expression('"hello"', {}, True)
    assert result == "hello"




def test_function_call_without_arguments():
    interpreter = JSInterpreter("")
    interpreter._functions['f'] = lambda _: 'bar'
    result = interpreter.interpret_expression('f()', {}, True)
    assert result == 'bar'


