import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_splice_with_non_integer_index():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('splice(1.5, 1)', {}, True)


def test_member_access_with_non_string_method():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('length(1)', {}, True)



def test_member_access_with_non_string_object_method():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('length(1)', {}, True)


def test_function_call_without_arguments():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('join()', {}, True)

def test_mutant_M112():
    interpreter = JSInterpreter('[1, 2, 3]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('splice(1, 1)', {}, True)
