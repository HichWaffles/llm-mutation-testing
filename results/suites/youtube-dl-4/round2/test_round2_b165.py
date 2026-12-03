import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError



def test_member_access_with_valid_length_method():
    interpreter = JSInterpreter('obj.length')
    result = interpreter.interpret_expression('obj.length', {'obj': [1, 2, 3]}, True)
    assert result == 3



















def test_operator_precedence_with_parentheses():
    interpreter = JSInterpreter('(1 + 2) * 3')
    result = interpreter.interpret_expression('(1 + 2) * 3', {}, True)
    assert result == 9

