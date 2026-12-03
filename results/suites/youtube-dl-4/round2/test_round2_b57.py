import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_member_access_with_valid_length_method():
    interpreter = JSInterpreter('{"length": 3}')
    result = interpreter.interpret_expression('"length"', {}, True)
    assert result == 'length'










