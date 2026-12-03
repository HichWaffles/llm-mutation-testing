import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_splice_with_non_integer_index():
    interpreter = JSInterpreter("[]")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("splice(1.5)", {}, True)


def test_member_access_with_non_string_method():
    interpreter = JSInterpreter("[]")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("slice(1, 2)", {}, True)



def test_member_access_with_non_string_object_method():
    interpreter = JSInterpreter("[]")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("slice(1, 2)", {}, True)



def test_mutant_M198():
    interpreter = JSInterpreter("[]")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("splice(1)", {}, True)
