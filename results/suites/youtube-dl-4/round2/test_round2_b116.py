import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError




def test_member_access_with_nonexistent_attribute_in_array():
    interpreter = JSInterpreter('["foo", "bar"]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('0.nonexistent', {'foo': 'bar'}, True)









def test_member_access_with_valid_length_method():
    interpreter = JSInterpreter('{"foo": "bar"}')
    assert interpreter.interpret_expression('foo.length', {'foo': 'bar'}, True) == 3

def test_function_call_with_extra_arguments_error_message():
    interpreter = JSInterpreter('{"foo": "bar"}')
    with pytest.raises(ExtractorError) as exc_info:
        interpreter.interpret_expression('foo(1, 2, 3)', {'foo': 'bar'}, True)
    assert 'Unsupported JS expression' in str(exc_info.value)

def test_index_access_with_function_call():
    interpreter = JSInterpreter('{"foo": "bar"}')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('foo(1)[2]', {'foo': 'bar'}, True)

def test_index_access_with_invalid_function_name():
    interpreter = JSInterpreter('{"foo": "bar"}')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('foo(1).invalidFunction', {'foo': 'bar'}, True)

def test_index_access_with_object_method_and_index():
    interpreter = JSInterpreter('{"foo": "bar"}')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('foo(1)[2]', {'foo': 'bar'}, True)

def test_index_access_with_object_method_and_invalid_index():
    interpreter = JSInterpreter('{"foo": "bar"}')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('foo(1).invalidIndex', {'foo': 'bar'}, True)

def test_index_access_with_object_method_and_non_integer_index():
    interpreter = JSInterpreter('{"foo": "bar"}')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('foo(1)["invalidIndex"]', {'foo': 'bar'}, True)

def test_index_access_with_object_method_and_negative_index():
    interpreter = JSInterpreter('{"foo": "bar"}')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('foo(1)[-1]', {'foo': 'bar'}, True)

def test_function_call_with_nonexistent_function():
    interpreter = JSInterpreter('{"foo": "bar"}')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('nonexistentFunction()', {'foo': 'bar'}, True)



def test_parentheses_with_invalid_function_call():
    interpreter = JSInterpreter('{"foo": "bar"}')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(foo(1, 2, 3))', {'foo': 'bar'}, True)



def test_parentheses_with_invalid_member_access_and_index_access():
    interpreter = JSInterpreter('{"foo": "bar"}')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(foo(1)[2])', {'foo': 'bar'}, True)

def test_parentheses_with_invalid_member_access_and_function_call():
    interpreter = JSInterpreter('{"foo": "bar"}')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(foo(1).invalidFunction)', {'foo': 'bar'}, True)

def test_parentheses_with_invalid_index_access_and_function_call():
    interpreter = JSInterpreter('{"foo": "bar"}')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(foo(1).invalidIndex)', {'foo': 'bar'}, True)

def test_parentheses_with_invalid_member_access_and_index_access_and_function_call():
    interpreter = JSInterpreter('{"foo": "bar"}')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(foo(1)[2].invalidFunction)', {'foo': 'bar'}, True)


def test_operator_precedence_with_parentheses():
    interpreter = JSInterpreter('{"foo": "bar"}')
    assert interpreter.interpret_expression('(1 + 2) * 3', {'foo': 'bar'}, True) == 9

def test_operator_precedence_with_invalid_expression():
    interpreter = JSInterpreter('{"foo": "bar"}')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('1 + 2 *', {'foo': 'bar'}, True)

def test_method_calls_on_objects():
    interpreter = JSInterpreter('{"foo": "bar"}')
    assert interpreter.interpret_expression('foo.split("")', {'foo': 'bar'}, True) == ['b', 'a', 'r']

def test_operator_precedence_with_parentheses_and_modulus():
    interpreter = JSInterpreter('{"foo": "bar"}')
    assert interpreter.interpret_expression('(1 + 2) % 3', {'foo': 'bar'}, True) == 0

def test_operator_precedence_with_parentheses_and_bitwise_operators():
    interpreter = JSInterpreter('{"foo": "bar"}')
    assert interpreter.interpret_expression('(1 + 2) & 3', {'foo': 'bar'}, True) == 3

def test_operator_precedence_with_parentheses_and_shift_operators():
    interpreter = JSInterpreter('{"foo": "bar"}')
