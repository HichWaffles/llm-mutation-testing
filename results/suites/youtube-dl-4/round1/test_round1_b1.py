import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError




def test_member_access_with_index():
    interpreter = JSInterpreter('')
    local_vars = {'x': [1, 2, 3]}
    result = interpreter.interpret_expression('x[1]', local_vars, True)
    assert result == 2




