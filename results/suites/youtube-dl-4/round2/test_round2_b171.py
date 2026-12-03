import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    interpreter = JSInterpreter("")
    assert interpreter.interpret_expression("", {}, 1) is None

def test_parentheses():
    interpreter = JSInterpreter("(1 + 2)")
    assert interpreter.interpret_expression("(1 + 2)", {}, 1) == 3


def test_variable_access():
    interpreter = JSInterpreter("a")
    local_vars = {"a": 1}
    assert interpreter.interpret_expression("a", local_vars, 1) == 1

def test_json_parsing():
    interpreter = JSInterpreter('"123"')
    assert interpreter.interpret_expression('"123"', {}, 1) == "123"




