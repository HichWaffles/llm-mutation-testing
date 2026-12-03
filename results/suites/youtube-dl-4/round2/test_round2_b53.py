import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_empty_expression():
    interpreter = JSInterpreter('')
    result = interpreter.interpret_expression('', {}, True)
    assert result is None




def test_parentheses_in_simple_addition():
    interpreter = JSInterpreter('(3 + 7)')
    result = interpreter.interpret_expression('(3 + 7)', {}, True)
    assert result == 10
