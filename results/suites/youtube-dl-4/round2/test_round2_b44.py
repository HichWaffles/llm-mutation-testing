import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    interpreter = JSInterpreter("")
    local_vars = {}
    result = interpreter.interpret_expression("", local_vars, allow_recursion=1)
    assert result is None

def test_single_variable_assignment():
    interpreter = JSInterpreter("x = 5")
    local_vars = {}
    interpreter.interpret_expression("x = 5", local_vars, allow_recursion=1)
    assert local_vars['x'] == 5

def test_variable_assignment_with_space():
    interpreter = JSInterpreter("x = 5")
    local_vars = {}
    interpreter.interpret_expression("x = 5", local_vars, allow_recursion=1)
    assert local_vars['x'] == 5

def test_variable_assignment_with_parens():
    interpreter = JSInterpreter("(x = 5)")
    local_vars = {}
    result = interpreter.interpret_expression("(x = 5)", local_vars, allow_recursion=1)
    assert result == 5
    assert local_vars['x'] == 5

def test_variable_assignment_with_index():
    interpreter = JSInterpreter("arr = [1, 2, 3]; arr[1] = 4")
    local_vars = {}
    interpreter.interpret_expression("arr = [1, 2, 3]", local_vars, allow_recursion=1)
    interpreter.interpret_expression("arr[1] = 4", local_vars, allow_recursion=1)
    assert local_vars['arr'] == [1, 4, 3]




def test_variable_assignment_with_invalid_expression():
    interpreter = JSInterpreter("x = 5; y = x + 1")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = 5; y = x + 1; z = a + b", local_vars, allow_recursion=1)

def test_variable_assignment_with_invalid_member_access():
    interpreter = JSInterpreter("obj = {x: 5}; obj.y = 6")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj = {x: 5}; obj.y = 6", local_vars, allow_recursion=1)

def test_variable_assignment_with_invalid_function_call():
    interpreter = JSInterpreter("x = 5; y = x + 1")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = 5; y = x + 1; z = invalid_function()", local_vars, allow_recursion=1)

def test_variable_assignment_with_invalid_parens():
    interpreter = JSInterpreter("(x = 5")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(x = 5", local_vars, allow_recursion=1)

def test_variable_assignment_with_invalid_index():
    interpreter = JSInterpreter("arr = [1, 2, 3]; arr[3] = 4")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("arr = [1, 2, 3]; arr[3] = 4", local_vars, allow_recursion=1)

def test_variable_assignment_with_invalid_member_access():
    interpreter = JSInterpreter("obj = {x: 5}; obj.y = 6")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj = {x: 5}; obj.y = 6", local_vars, allow_recursion=1)

def test_variable_assignment_with_invalid_function_call():
    interpreter = JSInterpreter("x = 5; y = x + 1")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = 5; y = x + 1; z = invalid_function()", local_vars, allow_recursion=1)

def test_variable_assignment_with_invalid_parens():
    interpreter = JSInterpreter("(x = 5")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(x = 5", local_vars, allow_recursion=1)

def test_variable_assignment_with_invalid_index():
    interpreter = JSInterpreter("arr = [1, 2, 3]; arr[3] = 4")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("arr = [1, 2, 3]; arr[3] = 4", local_vars, allow_recursion=1)
