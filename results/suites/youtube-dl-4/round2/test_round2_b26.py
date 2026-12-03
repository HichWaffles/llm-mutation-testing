import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_assignment_with_invalid_expression():
    interpreter = JSInterpreter("")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("a = 1 +", local_vars, allow_recursion=True)

def test_member_access_with_invalid_function_name():
    interpreter = JSInterpreter("")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("a.split(1", local_vars, allow_recursion=True)

def test_member_access_with_invalid_function_name_error_message():
    interpreter = JSInterpreter("")
    local_vars = {}
    with pytest.raises(ExtractorError) as exc_info:
        interpreter.interpret_expression("a.split(1", local_vars, allow_recursion=True)
    assert "Unsupported JS expression" in str(exc_info.value)

def test_member_access_with_invalid_function_name_error_message_2():
    interpreter = JSInterpreter("")
    local_vars = {}
    with pytest.raises(ExtractorError) as exc_info:
        interpreter.interpret_expression("a.split(1", local_vars, allow_recursion=True)
    assert "Unsupported JS expression" in str(exc_info.value)

def test_member_access_with_invalid_function_name_error_message_3():
    interpreter = JSInterpreter("")
    local_vars = {}
    with pytest.raises(ExtractorError) as exc_info:
        interpreter.interpret_expression("a.split(1", local_vars, allow_recursion=True)
    assert "Unsupported JS expression" in str(exc_info.value)

def test_member_access_with_invalid_function_name_error_message_4():
    interpreter = JSInterpreter("")
    local_vars = {}
    with pytest.raises(ExtractorError) as exc_info:
        interpreter.interpret_expression("a.split(1", local_vars, allow_recursion=True)
    assert "Unsupported JS expression" in str(exc_info.value)

def test_member_access_with_invalid_function_name_error_message_5():
    interpreter = JSInterpreter("")
    local_vars = {}
    with pytest.raises(ExtractorError) as exc_info:
        interpreter.interpret_expression("a.split(1", local_vars, allow_recursion=True)
    assert "Unsupported JS expression" in str(exc_info.value)

def test_assignment_with_invalid_expression():
    interpreter = JSInterpreter("")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("a = 1 +", local_vars, allow_recursion=True)

def test_member_access_with_invalid_index():
    interpreter = JSInterpreter("")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("a[1", local_vars, allow_recursion=True)

def test_member_access_with_valid_length_method():
    interpreter = JSInterpreter("")
    local_vars = {'a': [1, 2, 3]}
    result = interpreter.interpret_expression("a.length", local_vars, allow_recursion=True)
    assert result == 3

def test_function_call_with_extra_arguments_error_message():
    interpreter = JSInterpreter("")
    local_vars = {}
