import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_function_call_with_invalid_argument_type():
    interpreter = JSInterpreter('function foo(x) { return x; }')
    interpreter._functions['foo'] = lambda args: args[0]
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('foo("not a number")', {}, 1)






def test_function_call_with_extra_arguments_error_message():
    interpreter = JSInterpreter('function foo(x) { return x; }')
    interpreter._functions['foo'] = lambda args: args[0]
    with pytest.raises(ExtractorError) as exc_info:
        interpreter.interpret_expression('foo(1, 2)', {}, 1)
    assert 'Unsupported JS expression' in str(exc_info.value)







def test_function_call_with_nonexistent_function():
    interpreter = JSInterpreter('var arr = [1, 2, 3];')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('nonexistentFunction()', {}, 1)

def test_function_call_with_invalid_argument_type():
    interpreter = JSInterpreter('function foo(x) { return x; }')
    interpreter._functions['foo'] = lambda args: args[0]
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('foo("not a number")', {}, 1)



















def test_operator_precedence_with_parentheses_and_shift_operators_and_parentheses():
    interpreter = JSInterpreter('var x = 10; var y = 5; var z = 2;')
