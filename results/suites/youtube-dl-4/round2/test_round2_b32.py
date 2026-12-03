import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_empty_expression():
    interpreter = JSInterpreter('')
    local_vars = {}
    assert interpreter.interpret_expression('', local_vars, allow_recursion=True) is None




def test_single_value_as_string():
    interpreter = JSInterpreter('"hello"')
    local_vars = {}
    assert interpreter.interpret_expression('"hello"', local_vars, allow_recursion=True) == "hello"




# Remove the failing tests here and add new ones as needed
