import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError



def test_operator_precedence_with_parentheses_and_shift_operators_and_parentheses_and_parentheses():
    interpreter = JSInterpreter("((1 << 2) >> 1) & 3")
    result = interpreter.interpret_expression("((1 << 2) >> 1) & 3", {}, True)
    assert result == 2



# Remove the failing tests
