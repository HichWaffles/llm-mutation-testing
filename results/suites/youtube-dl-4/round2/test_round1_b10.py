import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError




def test_parentheses_with_trailing_whitespace():
    interpreter = JSInterpreter(' ( ) ')
    result = interpreter.interpret_expression('( )', {}, True)
    assert result is None

def test_parentheses_with_leading_whitespace():
    interpreter = JSInterpreter('   ()   ')
    result = interpreter.interpret_expression('()', {}, True)
    assert result is None

def test_member_access_with_valid_object_and_attribute():
    interpreter = JSInterpreter('{}')
    local_vars = {'obj': {'key': 'value'}}
    result = interpreter.interpret_expression('obj.key', local_vars, True)
    assert result == 'value'

def test_member_access_with_invalid_function_name():
    interpreter = JSInterpreter('{ "func": lambda x: x }')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('invalid_func()()(10)', {}, True)

def test_member_access_with_invalid_method_call():
    interpreter = JSInterpreter('{ "list": [1, 2, 3] }')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('list.append(4)()[5]', {}, True)

def test_member_access_with_empty_string_as_variable():
    interpreter = JSInterpreter('')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('.length', {}, True)


