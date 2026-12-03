import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError














def test_method_calls_on_objects():
    interpreter = JSInterpreter("")
    local_vars = {'str': 'example'}
    result = interpreter.interpret_expression('str.slice(1)', local_vars, allow_recursion=1)
    assert result == 'xample'
