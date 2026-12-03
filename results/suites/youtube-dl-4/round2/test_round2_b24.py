import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError





def test_assignment_with_invalid_expression():
    interpreter = JSInterpreter('a = b + c')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('a = b + c', {}, True)


def test_member_access_with_valid_length_method():
    interpreter = JSInterpreter('arr.length')
    result = interpreter.interpret_expression('arr.length', {'arr': [1, 2, 3]}, True)
    assert result == 3

def test_function_call_with_extra_arguments_error_message():
    interpreter = JSInterpreter('func(arg1, arg2, arg3)')
    with pytest.raises(ExtractorError) as exc_info:
        interpreter.interpret_expression('func(arg1, arg2, arg3)', {'func': lambda x, y, z: x + y + z}, True)
    assert 'Unsupported JS expression' in str(exc_info.value)

def test_index_access_with_function_call():
    interpreter = JSInterpreter('arr(func())')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('arr(func())', {'arr': [], 'func': lambda: 0}, True)

def test_index_access_with_invalid_function_name():
    interpreter = JSInterpreter('arr(invalidFunc())')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('arr(invalidFunc())', {'arr': []}, True)





def test_function_call_with_nonexistent_function():
    interpreter = JSInterpreter('nonexistentFunc()')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('nonexistentFunc()', {}, True)



def test_parentheses_with_invalid_function_call():
    interpreter = JSInterpreter('(invalidFunc())')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(invalidFunc())', {}, True)




def test_parentheses_with_invalid_member_access_and_function_call():
    interpreter = JSInterpreter('(obj.method(invalidFunc()))')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(obj.method(invalidFunc()))', {'obj': {'method': lambda x: x}, 'invalidFunc': lambda: 0}, True)

def test_parentheses_with_invalid_index_access_and_function_call():
    interpreter = JSInterpreter('(arr[invalidFunc()])')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(arr[invalidFunc()])', {'arr': [], 'invalidFunc': lambda: 0}, True)

def test_parentheses_with_invalid_member_access_and_index_access_and_function_call():
    interpreter = JSInterpreter('(obj.method(invalidFunc(), index))')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(obj.method(invalidFunc(), index))', {'obj': {'method': lambda x, y: x + y}, 'invalidFunc': lambda: 0, 'index': 0}, True)


def test_operator_precedence_with_parentheses():
    interpreter = JSInterpreter('(a + b) * c')
    result = interpreter.interpret_expression('(a + b) * c', {'a': 1, 'b': 2, 'c': 3}, True)
    assert result == 9

def test_operator_precedence_with_invalid_expression():
    interpreter = JSInterpreter('a + b * c + d')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('a + b * c + d', {'a': 1, 'b': 2, 'c': 3, 'd': 4}, True)


def test_operator_precedence_with_parentheses_and_modulus():
    interpreter = JSInterpreter('(a + b) % c')
    result = interpreter.interpret_expression('(a + b) % c', {'a': 1, 'b': 2, 'c': 3}, True)
    assert result == 0

def test_operator_precedence_with_parentheses_and_bitwise_operators():
    interpreter = JSInterpreter('(a + b) & c')
    result = interpreter.interpret_expression('(a + b) & c', {'a': 1, 'b': 2, 'c': 3}, True)
    assert result == 3

def test_operator_precedence_with_parentheses_and_shift_operators():
    interpreter = JSInterpreter('(a + b) << c')
    result = interpreter.interpret_expression('(a + b) << c', {'a': 1, 'b': 2, 'c': 3}, True)
    assert result == 24

def test_operator_precedence_with_parentheses_and_parentheses():
    interpreter = JSInterpreter('((a + b) * c)')
    result = interpreter.interpret_expression('((a + b) * c)', {'a': 1, 'b': 2, 'c': 3}, True)
    assert result == 9
