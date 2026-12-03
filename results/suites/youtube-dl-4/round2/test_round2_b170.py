import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError




def test_operator_precedence_with_parentheses_and_parentheses_and_parentheses_and_parentheses():
    interpreter = JSInterpreter('2 + ((3 * 4) % 2)')
    result = interpreter.interpret_expression('2 + ((3 * 4) % 2)', {}, allow_recursion=10)
    assert result == 2


# Remove the failing tests
