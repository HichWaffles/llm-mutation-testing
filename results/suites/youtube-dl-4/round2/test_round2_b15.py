import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    interpreter = JSInterpreter("")
    assert interpreter.interpret_expression("", {}, True) is None

def test_parentheses():
    interpreter = JSInterpreter("")
    assert interpreter.interpret_expression("(1 + 2)", {}, True) == 3

def test_assignment():
    interpreter = JSInterpreter("")
    assert interpreter.interpret_expression("x = 5", {"x": 0}, True) == 5
    assert interpreter.interpret_expression("x[0] = 10", {"x": [0, 0]}, True) == 10

def test_variable_access():
    interpreter = JSInterpreter("")
    assert interpreter.interpret_expression("x", {"x": 42}, True) == 42

def test_member_access():
    interpreter = JSInterpreter("")
    assert interpreter.interpret_expression("x.length", {"x": [1, 2, 3]}, True) == 3





def test_invalid_function_call():
    interpreter = JSInterpreter("")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x(1, 2, 3)", {"x": lambda a, b: a + b}, True)



def test_invalid_parentheses():
    interpreter = JSInterpreter("")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(1 + 2", {}, True)


def test_invalid_function_call_with_args():
    interpreter = JSInterpreter("")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x(1, 2, 3)", {"x": lambda a, b: a + b}, True)



def test_invalid_parentheses_with_index():
    interpreter = JSInterpreter("")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(1 + 2", {"x": [0, 0]}, True)

def test_invalid_member_access_with_index_and_member():
    interpreter = JSInterpreter("")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x[None].length", {"x": [1, 2, 3]}, True)

def test_invalid_function_call_with_index_and_member():
    interpreter = JSInterpreter("")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x[None](1, 2)", {"x": [1, 2, 3]}, True)

def test_invalid_assignment_with_index_and_member():
    interpreter = JSInterpreter("")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x[None][0] = 10", {"x": [0, 0]}, True)

def test_invalid_variable_access_with_index_and_member():
    interpreter = JSInterpreter("")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("y[0].length", {"x": 42}, True)

def test_invalid_parentheses_with_index_and_member():
    interpreter = JSInterpreter("")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(1 + 2", {"x": [0, 0]}, True)

def test_invalid_member_access_with_index_and_member_and_args():
    interpreter = JSInterpreter("")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x[None].length(1, 2)", {"x": [1, 2, 3]}, True)
