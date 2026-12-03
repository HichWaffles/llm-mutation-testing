import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_parentheses_with_invalid_function_call():
    interpreter = JSInterpreter("()")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("foo()", {}, 1)





def test_parentheses_with_invalid_index_access_and_function_call():
    interpreter = JSInterpreter("()")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("foo[0]()", {}, 1)

