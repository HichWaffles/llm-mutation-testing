import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError









def test_operator_precedence_with_parentheses_and_shift_operators_and_parentheses_and_parentheses():
    interpreter = JSInterpreter("(((2 << 3) >> 4) << 5) * 6")
    result = interpreter.interpret_expression("(((2 << 3) >> 4) << 5) * 6", {}, True)
    assert result == 192


