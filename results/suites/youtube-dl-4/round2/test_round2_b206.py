import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    interpreter = JSInterpreter("")
    result = interpreter.interpret_expression("", {}, True)
    assert result is None

@pytest.mark.parametrize("expr, expected", [
    ("(2 + 3)", 5),
    ("((2 + 3))", 5),
    ("(((2 + 3)))", 5),
    ("((((2 + 3))))", 5),
    ("((((((2 + 3))))))", 5),
])
def test_simple_arithmetic(expr, expected):
    interpreter = JSInterpreter("")
    result = interpreter.interpret_expression(expr, {}, True)
    assert result == expected


