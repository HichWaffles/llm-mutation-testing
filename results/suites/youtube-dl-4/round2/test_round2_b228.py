import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError




def test_operator_precedence_with_parentheses_and_parentheses_and_parentheses_and_parentheses():
    interpreter = JSInterpreter("((1 + 2) * 3) * 4")
    result = interpreter.interpret_expression("(1 + 2) * 3 * 4", {}, allow_recursion=10)
    assert result == 36

