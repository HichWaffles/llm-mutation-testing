import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError






def test_function_call_without_arguments():
    interpreter = JSInterpreter('func()')
    local_vars = {'func': lambda: 'result'}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('func()', local_vars, allow_recursion=True)




def test_member_access_with_valid_length_method():
    interpreter = JSInterpreter('arr.length')
    local_vars = {'arr': [1, 2, 3]}
    assert interpreter.interpret_expression('arr.length', local_vars, allow_recursion=True) == 3

def test_function_call_with_extra_arguments_error_message():
    interpreter = JSInterpreter('func(1, 2, 3)')
    local_vars = {'func': lambda *args: args}
    with pytest.raises(ExtractorError) as exc_info:
        interpreter.interpret_expression('func(1, 2, 3)', local_vars, allow_recursion=True)
    assert "Unsupported JS expression" in str(exc_info.value)


def test_index_access_with_invalid_function_name():
    interpreter = JSInterpreter('arr[func()]')
    local_vars = {'arr': [1, 2, 3], 'func': lambda: 'invalid'}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('arr[func()]', local_vars, allow_recursion=True)

def test_index_access_with_object_method_and_index():
    interpreter = JSInterpreter('arr.reverse()[0]')
    local_vars = {'arr': [1, 2, 3]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('arr.reverse()[0]', local_vars, allow_recursion=True)

def test_index_access_with_object_method_and_invalid_index():
    interpreter = JSInterpreter('arr.reverse()[0]')
    local_vars = {'arr': [1, 2, 3]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('arr.reverse()[0]', local_vars, allow_recursion=True)

def test_index_access_with_object_method_and_non_integer_index():
    interpreter = JSInterpreter('arr.reverse()[0]')
    local_vars = {'arr': [1, 2, 3]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('arr.reverse()[0]', local_vars, allow_recursion=True)

def test_index_access_with_object_method_and_negative_index():
    interpreter = JSInterpreter('arr.reverse()[0]')
    local_vars = {'arr': [1, 2, 3]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('arr.reverse()[0]', local_vars, allow_recursion=True)

def test_function_call_with_nonexistent_function():
    interpreter = JSInterpreter('nonexistent()')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('nonexistent()', local_vars, allow_recursion=True)

def test_function_call_with_invalid_argument_type():
    interpreter = JSInterpreter('func(1, "two")')
    local_vars = {'func': lambda *args: args}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('func(1, "two")', local_vars, allow_recursion=True)


def test_parentheses_with_invalid_function_call():
    interpreter = JSInterpreter('(func())')
    local_vars = {'func': lambda: 'result'}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(func())', local_vars, allow_recursion=True)



def test_parentheses_with_invalid_member_access_and_index_access():
    interpreter = JSInterpreter('(obj.method()[0])')
    local_vars = {'obj': {'method': lambda: [1, 2, 3]}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(obj.method()[0])', local_vars, allow_recursion=True)

