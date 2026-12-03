import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError












def test_assignment():
    interpreter = JSInterpreter("x = 10")
    result = interpreter.interpret_expression("x = 10", {}, True)
    assert result == 10


