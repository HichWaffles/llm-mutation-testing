import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_interpret_expression_increment_recursion():
    interpreter = JSInterpreter("x = 1 + 1", {"x": 0})
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = 1 + 1", {"x": 0}, 0)















