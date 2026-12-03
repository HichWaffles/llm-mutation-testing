import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    interpreter = JSInterpreter("")
    result = interpreter.interpret_expression("", {}, True)
    assert result is None

def test_single_variable():
    interpreter = JSInterpreter("")
    local_vars = {"x": 42}
    result = interpreter.interpret_expression("x", local_vars, True)
    assert result == 42

def test_single_number():
    interpreter = JSInterpreter("")
    result = interpreter.interpret_expression("123", {}, True)
    assert result == 123

def test_parentheses():
    interpreter = JSInterpreter("")
    result = interpreter.interpret_expression("(1 + 2) * 3", {}, True)
    assert result == 9

def test_assignment():
    interpreter = JSInterpreter("")
    local_vars = {}
    result = interpreter.interpret_expression("x = 42", local_vars, True)
    assert result == 42
    assert local_vars["x"] == 42

def test_member_access():
    interpreter = JSInterpreter("")
    local_vars = {"obj": {"x": 42}}
    result = interpreter.interpret_expression("obj.x", local_vars, True)
    assert result == 42







def test_invalid_parentheses():
    interpreter = JSInterpreter("")
    with pytest.raises(ExtractorError) as exc_info:
        interpreter.interpret_expression("(1 + 2 * 3", {}, True)
    assert "Premature end of parens" in str(exc_info.value)









def test_invalid_index_member_function():
    interpreter = JSInterpreter("")
    local_vars = {"arr": []}
    with pytest.raises(ExtractorError) as exc_info:
        interpreter.interpret_expression("arr[0].invalid_function()", local_vars, True)
    assert "Unsupported JS expression" in str(exc_info.value)


def test_invalid_index_invalid_function_call():
    interpreter = JSInterpreter("")
    local_vars = {"arr": []}
    with pytest.raises(ExtractorError) as exc_info:
        interpreter.interpret_expression("arr[0].invalid_function()", local_vars, True)
    assert "Unsupported JS expression" in str(exc_info.value)

def test_invalid_index_invalid_operator():
    interpreter = JSInterpreter("")
    local_vars = {"arr": []}
