import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError










def test_assignment_with_invalid_expression():
    interpreter = JSInterpreter('var x = 1; x = y + 1')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('x = y + 1', {'x': 1}, True)



def test_function_call_with_extra_arguments_error_message():
    interpreter = JSInterpreter('function add(a, b) { return a + b; } add(1, 2, 3)')
    with pytest.raises(ExtractorError) as exc_info:
        interpreter.interpret_expression('add(1, 2, 3)', {}, True)
    assert 'Unsupported JS expression' in str(exc_info.value)






def test_function_call_with_nonexistent_function():
    interpreter = JSInterpreter('nonexistentFunction()')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('nonexistentFunction()', {}, True)

def test_function_call_with_invalid_argument_type():
    interpreter = JSInterpreter('function add(a, b) { return a + b; } add(1, "2")')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('add(1, "2")', {}, True)










def test_operator_precedence_with_parentheses():
    interpreter = JSInterpreter('(1 + 2) * 3')
    assert interpreter.interpret_expression('(1 + 2) * 3', {}, True) == 9

def test_operator_precedence_with_invalid_expression():
    interpreter = JSInterpreter('1 + 2 * 3')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('1 + 2 * 3', {}, True)










