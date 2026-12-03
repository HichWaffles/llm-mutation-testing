import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_empty_expression():
    js = JSInterpreter('')
    result = js.interpret_expression('', {}, True)
    assert result is None




def test_single_variable_assignment():
    js = JSInterpreter('{}')
    local_vars = {}
    result = js.interpret_expression('x = 5', local_vars, allow_recursion=True)
    assert result == 5 and 'x' in local_vars and local_vars['x'] == 5








