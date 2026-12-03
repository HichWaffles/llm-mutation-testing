import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_splice_with_non_integer_index():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('splice(1.5, 1)', {}, True)


def test_member_access_with_non_string_method():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('split(1)', {}, True)



def test_member_access_with_non_string_object_method():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('1.reverse', {}, True)









def test_assignment_with_invalid_expression():
    interpreter = JSInterpreter('')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('x = y + z', {}, True)



def test_function_call_with_extra_arguments_error_message():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError) as exc_info:
        interpreter.interpret_expression('join(1, 2)', {}, True)
    assert 'Unsupported JS expression' in str(exc_info.value)

def test_index_access_with_function_call():
    interpreter = JSInterpreter('[1, 2, 3]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('array(1)', {}, True)

def test_index_access_with_invalid_function_name():
    interpreter = JSInterpreter('[1, 2, 3]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('invalidFunction(1)', {}, True)





def test_function_call_with_nonexistent_function():
    interpreter = JSInterpreter('')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('nonexistentFunction()', {}, True)

def test_function_call_with_invalid_argument_type():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('join(1)', {}, True)

def test_parentheses_with_invalid_expression():
    interpreter = JSInterpreter('')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(1 + 2', {}, True)

def test_parentheses_with_invalid_function_call():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(join(1, 2)', {}, True)

def test_parentheses_with_invalid_member_access():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(array.length', {}, True)

def test_parentheses_with_invalid_index_access():
    interpreter = JSInterpreter('[1, 2, 3]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(array[5]', {}, True)



def test_parentheses_with_invalid_index_access_and_function_call():
    interpreter = JSInterpreter('[1, 2, 3]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(array[5], join(1, 2))', {}, True)



def test_operator_precedence_with_parentheses():
    interpreter = JSInterpreter('')
    result = interpreter.interpret_expression('(1 + 2) * 3', {}, True)
    assert result == 9

def test_operator_precedence_with_invalid_expression():
    interpreter = JSInterpreter('')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('1 + 2 *', {}, True)

def test_method_calls_on_objects():
    interpreter = JSInterpreter('{"array": [1, 2, 3]}')
    result = interpreter.interpret_expression('array.reverse()', {'array': [1, 2, 3]}, True)
    assert result == [3, 2, 1]

def test_operator_precedence_with_parentheses_and_modulus():
    interpreter = JSInterpreter('')
    result = interpreter.interpret_expression('(1 + 2) % 3', {}, True)
    assert result == 0

def test_operator_precedence_with_parentheses_and_bitwise_operators():
    interpreter = JSInterpreter('')
    result = interpreter.interpret_expression('(1 + 2) & 3', {}, True)
    assert result == 3

def test_operator_precedence_with_parentheses_and_shift_operators():
    interpreter = JSInterpreter('')
    result = interpreter.interpret_expression('(1 + 2) << 1', {}, True)
    assert result == 6

def test_operator_precedence_with_parentheses_and_parentheses():
    interpreter = JSInterpreter('')
    result = interpreter.interpret_expression('((1 + 2) * 3)', {}, True)
    assert result == 9




def test_operator_precedence_with_parentheses_and_parentheses_and_parentheses():
    interpreter = JSInterpreter('')
    result = interpreter.interpret_expression('(((1 + 2) * 3))', {}, True)
    assert result == 9


def test_operator_precedence_with_parentheses():
    interpreter = JSInterpreter('')
    result = interpreter.interpret_expression('(1 + 2) * 3', {}, True)
    assert result == 9

def test_valid_member_access():
    interpreter = JSInterpreter('{"array": [1, 2, 3]}')
    result = interpreter.interpret_expression('array.length', {'array': [1, 2, 3]}, True)
    assert result == 3

def test_assignment_with_invalid_expression():
    interpreter = JSInterpreter('')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('x = y + z', {}, True)

def test_function_call_with_invalid_expression():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('join(1, 2)', {}, True)






def test_member_access():
    interpreter = JSInterpreter('{"array": [1, 2, 3]}')
    result = interpreter.interpret_expression('array[1]', {'array': [1, 2, 3]}, True)
    assert result == 2

def test_empty_expression():
    interpreter = JSInterpreter('')
    result = interpreter.interpret_expression('', {}, True)
    assert result is None

def test_function_call_with_invalid_argument_value_type_count_order_value():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('join(1, 2, 3)', {}, True)

def test_operator_precedence_with_unary_operator():
    interpreter = JSInterpreter('')
    result = interpreter.interpret_expression('-1 + 2', {}, True)
    assert result == 1

def test_operator_precedence_with_parentheses_and_modulus():
    interpreter = JSInterpreter('')
    result = interpreter.interpret_expression('(1 + 2) % 3', {}, True)
    assert result == 0

def test_operator_precedence_with_parentheses_and_bitwise_operators():
    interpreter = JSInterpreter('')
    result = interpreter.interpret_expression('(1 + 2) & 3', {}, True)
    assert result == 3

def test_operator_precedence_with_parentheses_and_shift_operators():
    interpreter = JSInterpreter('')
    result = interpreter.interpret_expression('(1 + 2) << 1', {}, True)
