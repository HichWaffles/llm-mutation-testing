import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError





def test_member_access_with_nonexistent_attribute_in_array():
    interpreter = JSInterpreter('["a", "b"]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('0.length', {}, True)

def test_function_call_without_arguments():
    interpreter = JSInterpreter('{"foo": "bar"}')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('foo()', {}, True)






def test_member_access_with_nonexistent_attribute_in_array():
    interpreter = JSInterpreter('["a", "b"]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('0.length', {}, True)

def test_member_access_with_nonexistent_attribute_in_array_with_index():
    interpreter = JSInterpreter('["a", "b"]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('1.length', {}, True)

def test_member_access_with_nonexistent_attribute_in_array_with_negative_index():
    interpreter = JSInterpreter('["a", "b"]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('-1.length', {}, True)

def test_member_access_with_nonexistent_attribute_in_array_with_large_index():
    interpreter = JSInterpreter('["a", "b"]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('2.length', {}, True)

def test_member_access_with_nonexistent_attribute_in_array_with_string_index():
    interpreter = JSInterpreter('["a", "b"]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('"0".length', {}, True)

def test_member_access_with_nonexistent_attribute_in_array_with_float_index():
    interpreter = JSInterpreter('["a", "b"]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('0.5.length', {}, True)



def test_member_access_with_nonexistent_attribute_in_array_with_empty_string_index():
    interpreter = JSInterpreter('["a", "b"]')
