import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError








def test_member_access_with_valid_length_method():
    interpreter = JSInterpreter('')
    local_vars = {'array': [1, 2, 3]}
    assert interpreter.interpret_expression('array.length', local_vars, True) == 3

def test_function_call_with_extra_arguments_error_message():
    interpreter = JSInterpreter('')
    local_vars = {'func': lambda x, y: x + y}
    with pytest.raises(ExtractorError) as exc_info:
        interpreter.interpret_expression('func(1, 2, 3)', local_vars, True)
    assert 'Unsupported JS expression' in str(exc_info.value)

def test_index_access_with_function_call():
    interpreter = JSInterpreter('')
    local_vars = {'array': [1, 2, 3]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('array(func(1, 2))', local_vars, True)

def test_index_access_with_invalid_function_name():
    interpreter = JSInterpreter('')
    local_vars = {'array': [1, 2, 3]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('array(invalidFunc())', local_vars, True)

def test_index_access_with_object_method_and_index():
    interpreter = JSInterpreter('')
    local_vars = {'array': [1, 2, 3]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('array.reverse()[0]', local_vars, True)

def test_index_access_with_object_method_and_invalid_index():
    interpreter = JSInterpreter('')
    local_vars = {'array': [1, 2, 3]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('array.reverse()[1]', local_vars, True)

def test_index_access_with_object_method_and_non_integer_index():
    interpreter = JSInterpreter('')
    local_vars = {'array': [1, 2, 3]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('array.reverse()["1"]', local_vars, True)

def test_index_access_with_object_method_and_negative_index():
    interpreter = JSInterpreter('')
    local_vars = {'array': [1, 2, 3]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('array.reverse()[-1]', local_vars, True)

def test_function_call_with_nonexistent_function():
    interpreter = JSInterpreter('')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('nonexistentFunc()', local_vars, True)

def test_function_call_with_invalid_argument_type():
    interpreter = JSInterpreter('')
    local_vars = {'func': lambda x: x + 1}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('func("1")', local_vars, True)


def test_parentheses_with_invalid_function_call():
    interpreter = JSInterpreter('')
    local_vars = {'func': lambda x: x + 1}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(func(1, 2))', local_vars, True)



def test_parentheses_with_invalid_member_access_and_index_access():
    interpreter = JSInterpreter('')
    local_vars = {'array': [1, 2, 3]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(array[1].method())', local_vars, True)


def test_parentheses_with_invalid_index_access_and_function_call():
    interpreter = JSInterpreter('')
    local_vars = {'array': [1, 2, 3]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(array[1].method())', local_vars, True)

def test_parentheses_with_invalid_member_access_and_index_access_and_function_call():
    interpreter = JSInterpreter('')
    local_vars = {'array': [1, 2, 3]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(array[1].method())', local_vars, True)


def test_operator_precedence_with_parentheses():
    interpreter = JSInterpreter('')
    local_vars = {}
    assert interpreter.interpret_expression('(1 + 2) * 3', local_vars, True) == 9

def test_operator_precedence_with_invalid_expression():
    interpreter = JSInterpreter('')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('1 + 2 *', local_vars, True)


def test_operator_precedence_with_parentheses_and_modulus():
    interpreter = JSInterpreter('')
    local_vars = {}
    assert interpreter.interpret_expression('(1 + 2) % 3', local_vars, True) == 0

def test_operator_precedence_with_parentheses_and_bitwise_operators():
    interpreter = JSInterpreter('')
    local_vars = {}
    assert interpreter.interpret_expression('(1 + 2) & 3', local_vars, True) == 3

def test_operator_precedence_with_parentheses_and_shift_operators():
    interpreter = JSInterpreter('')
    local_vars = {}
    assert interpreter.interpret_expression('(1 + 2) << 1', local_vars, True) == 6

def test_operator_precedence_with_parentheses_and_parentheses():
    interpreter = JSInterpreter('')
    local_vars = {}
    assert interpreter.interpret_expression('((1 + 2) * 3)', local_vars, True) == 9




def test_operator_precedence_with_parentheses_and_parentheses_and_parentheses():
    interpreter = JSInterpreter('')
    local_vars = {}
    assert interpreter.interpret_expression('(((1 + 2) * 3))', local_vars, True) == 9


def test_operator_precedence_with_parentheses():
    interpreter = JSInterpreter('')
    local_vars = {}
