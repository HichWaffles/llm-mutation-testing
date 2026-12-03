import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError












def test_assignment():
    interpreter = JSInterpreter("x = 10")
    result = interpreter.interpret_expression("x = 10", {}, 10)
    assert result == 10



def test_empty_expression():
    interpreter = JSInterpreter("")
    result = interpreter.interpret_expression("", {}, 10)
    assert result is None

def test_function_call_with_invalid_expression():
    interpreter = JSInterpreter("func('invalid')")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("func('invalid')", {}, 10)

