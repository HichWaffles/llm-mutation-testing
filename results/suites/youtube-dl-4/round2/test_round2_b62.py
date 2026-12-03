import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError










def test_index_access_with_function_call():
    interpreter = JSInterpreter('["a", "b"]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('[0].pop() + [1]', {}, True)


def test_parentheses_with_invalid_expression():
    interpreter = JSInterpreter('{"foo": []}')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(XX, XX)', {}, True)
