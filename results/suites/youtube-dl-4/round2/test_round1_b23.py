import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError






def test_index_access_with_function_call():
    interpreter = JSInterpreter('')
    local_vars = {'arr': [1, 2, 3]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('arr(someFunction())', local_vars, True)

def test_index_access_with_invalid_function_name():
    interpreter = JSInterpreter('')
    local_vars = {'arr': [1, 2, 3]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('arr(someInvalidFunction())', local_vars, True)



def test_index_access_with_object_method_and_index():
    interpreter = JSInterpreter('')
    local_vars = {'obj': {'arr': [1, 2, 3]}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('obj.arr.reverse()[0]', local_vars, True)

def test_index_access_with_object_method_and_invalid_index():
    interpreter = JSInterpreter('')
    local_vars = {'obj': {'arr': [1, 2, 3]}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('obj.arr.reverse()[5]', local_vars, True)

def test_index_access_with_object_method_and_non_integer_index():
    interpreter = JSInterpreter('')
    local_vars = {'obj': {'arr': [1, 2, 3]}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('obj.arr.reverse()["a"]', local_vars, True)

def test_index_access_with_object_method_and_negative_index():
    interpreter = JSInterpreter('')
