import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_mutant_M122():
    interpreter = JSInterpreter('x = 10')
    local_vars = {}
    result = interpreter.interpret_expression('x = 20', local_vars, 1)
    assert local_vars['x'] == 20

def test_mutant_M122_with_invalid_expression():
    interpreter = JSInterpreter('x = 10')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('x = 20 +', local_vars, 1)
