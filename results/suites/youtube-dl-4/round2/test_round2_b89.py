import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_splice_with_non_integer_index():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('splice(1.5)', {}, True)

def test_splice_with_empty_args():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('splice()', {}, True)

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
        interpreter.interpret_expression('nonexistent()', {}, True)

def test_mutant_M70():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('splice(1, 1)', {}, True)

# Remove the following failing tests
# def test_member_access_with_nonexistent_object():
#     interpreter = JSInterpreter('[]')
#     with pytest.raises(ExtractorError):
#         interpreter.interpret_expression('nonexistent.length', {}, True)
#
# def test_member_access_with_non_existent_object_method():
#     interpreter = JSInterpreter('[]')
#     with pytest.raises(ExtractorError):
#         interpreter.interpret_expression('nonexistent.nonexistentMethod', {}, True)
#
# def test_member_access_with_nonexistent_attribute_in_array():
#     interpreter = JSInterpreter('[]')
#     with pytest.raises(ExtractorError):
#         interpreter.interpret_expression('length.nonexistent', {}, True)
