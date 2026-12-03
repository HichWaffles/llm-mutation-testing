import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_assignment_with_invalid_expression():
    interpreter = JSInterpreter('')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('a = 1 +', local_vars, allow_recursion=1)




def test_member_access_with_invalid_index():
    interpreter = JSInterpreter('')
    local_vars = {'arr': [1, 2, 3]}
    with pytest.raises(IndexError):
        interpreter.interpret_expression('arr[3]', local_vars, allow_recursion=1)

def test_member_access_with_valid_length_method():
    interpreter = JSInterpreter('')
    local_vars = {'arr': [1, 2, 3]}
    result = interpreter.interpret_expression('arr.length', local_vars, allow_recursion=1)
    assert result == 3



def test_function_call_with_extra_arguments_error_message():
    interpreter = JSInterpreter('')
    local_vars = {'obj': {}}
    with pytest.raises(ExtractorError) as excinfo:
        interpreter.interpret_expression('myFunction(arg1, arg2, arg3)', local_vars, allow_recursion=1)
    assert 'Unsupported JS expression' in str(excinfo.value).strip()
