import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_assignment_with_valid_variable_name():
    interpreter = JSInterpreter("")
    local_vars = {}
    result = interpreter.interpret_expression("out = 42", local_vars, allow_recursion=True)
    assert result == 42
    assert local_vars["out"] == 42

def test_assignment_with_index():
    interpreter = JSInterpreter("")
    local_vars = {"arr": [1, 2, 3]}
    result = interpreter.interpret_expression("arr[1] = 42", local_vars, allow_recursion=True)
    assert result == 42
    assert local_vars["arr"] == [1, 42, 3]



def test_assignment_with_invalid_expression():
    interpreter = JSInterpreter("")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("out = 42 +", local_vars, allow_recursion=True)

def test_assignment_with_invalid_operator():
    interpreter = JSInterpreter("")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("out = 42 ++ 2", local_vars, allow_recursion=True)

def test_assignment_with_invalid_member_access():
    interpreter = JSInterpreter("")
    local_vars = {"obj": {"key": "value"}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['invalid_key'] = 'new_value'", local_vars, allow_recursion=True)

def test_assignment_with_invalid_function_call():
    interpreter = JSInterpreter("")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("Math.max(1, 2, 3) = 4", local_vars, allow_recursion=True)


def test_assignment_with_invalid_variable_type():
    interpreter = JSInterpreter("")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("out = '42' + 2", local_vars, allow_recursion=True)

def test_assignment_with_invalid_operator_type():
    interpreter = JSInterpreter("")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("out = '42' ++ 2", local_vars, allow_recursion=True)

def test_assignment_with_invalid_member_access_type():
    interpreter = JSInterpreter("")
    local_vars = {"obj": {"key": "value"}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['invalid_key'] = 'new_value'", local_vars, allow_recursion=True)

def test_assignment_with_invalid_function_call_type():
    interpreter = JSInterpreter("")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("Math.max(1, 2, 3) = 4", local_vars, allow_recursion=True)


def test_assignment_with_invalid_variable_value():
    interpreter = JSInterpreter("")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("out = '42' + '2'", local_vars, allow_recursion=True)

def test_assignment_with_invalid_operator_value():
    interpreter = JSInterpreter("")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("out = '42' ++ '2'", local_vars, allow_recursion=True)

def test_assignment_with_invalid_member_access_value():
    interpreter = JSInterpreter("")
