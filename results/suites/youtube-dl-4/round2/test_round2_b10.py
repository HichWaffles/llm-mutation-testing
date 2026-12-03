import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError




def test_empty_string_expression():
    interpreter = JSInterpreter("")
    local_vars = {}
    result = interpreter.interpret_expression("", local_vars, True)
    assert result is None




