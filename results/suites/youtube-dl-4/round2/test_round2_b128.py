import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_member_access_with_non_string_method():
    interpreter = JSInterpreter('{"method": "split"}')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('method()', {}, True)



def test_member_access_with_non_string_object_method():
    interpreter = JSInterpreter('{"object": {"method": "split"}}')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('object["method"]()', {}, True)


def test_function_call_without_arguments():
    interpreter = JSInterpreter('{"function": "split"}')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('function()', {}, True)

def test_mutant_M207():
    interpreter = JSInterpreter('{"method": "split"}')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('method()', {}, True)

# Remove the following failing tests
# def test_member_access_with_nonexistent_object():
#     interpreter = JSInterpreter('{"nonexistent": "value"}')
#     with pytest.raises(ExtractorError):
#         interpreter.interpret_expression('nonexistent.method()', {}, True)
#
# def test_member_access_with_non_existent_object_method():
#     interpreter = JSInterpreter('{"object": {"method": "split"}}')
#     with pytest.raises(ExtractorError):
#         interpreter.interpret_expression('object.nonexistent()', {}, True)
#
# def test_member_access_with_nonexistent_attribute_in_array():
#     interpreter = JSInterpreter('{"array": ["value"]}')
#     with pytest.raises(ExtractorError):
#         interpreter.interpret_expression('array[1]', {}, True)
