import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    interpreter = JSInterpreter("")
    assert interpreter.interpret_expression("", {}, allow_recursion=1) is None

def test_parentheses_expression():
    interpreter = JSInterpreter("(1 + 2)")
    assert interpreter.interpret_expression("(1 + 2)", {}, allow_recursion=1) == 3

def test_assignment_operator():
    interpreter = JSInterpreter("a = 5")
    assert interpreter.interpret_expression("a = 5", {"a": 0}, allow_recursion=1) == 5

def test_variable_access():
    interpreter = JSInterpreter("a")
    assert interpreter.interpret_expression("a", {"a": 10}, allow_recursion=1) == 10

def test_member_access():
    interpreter = JSInterpreter("obj.length")
    assert interpreter.interpret_expression("obj.length", {"obj": [1, 2, 3]}, allow_recursion=1) == 3







def test_invalid_operator():
    with pytest.raises(ExtractorError):
        interpreter = JSInterpreter("1 +")
        interpreter.interpret_expression("1 +", {}, allow_recursion=1)


def test_invalid_parentheses():
    with pytest.raises(ExtractorError):
        interpreter = JSInterpreter("(1 + 2")
        interpreter.interpret_expression("(1 + 2", {}, allow_recursion=1)


def test_invalid_member_access_with_index():
    with pytest.raises(ExtractorError):
        interpreter = JSInterpreter("a[10].unknown")
        interpreter.interpret_expression("a[10].unknown", {"a": [1, 2, 3]}, allow_recursion=1)

def test_invalid_function_call_with_index():
    with pytest.raises(ExtractorError):
        interpreter = JSInterpreter("a[10].unknown()")
        interpreter.interpret_expression("a[10].unknown()", {"a": [1, 2, 3]}, allow_recursion=1)

def test_invalid_operator_with_index():
    with pytest.raises(ExtractorError):
        interpreter = JSInterpreter("1 + 2[10]")
        interpreter.interpret_expression("1 + 2[10]", {}, allow_recursion=1)


def test_invalid_parentheses_with_index():
    with pytest.raises(ExtractorError):
        interpreter = JSInterpreter("(1 + 2[10]")
        interpreter.interpret_expression("(1 + 2[10]", {}, allow_recursion=1)


def test_invalid_member_access_with_index_and_operator():
    with pytest.raises(ExtractorError):
        interpreter = JSInterpreter("a[10].unknown + 5")
        interpreter.interpret_expression("a[10].unknown + 5", {"a": [1, 2, 3]}, allow_recursion=1)

def test_invalid_function_call_with_index_and_operator():
    with pytest.raises(ExtractorError):
        interpreter = JSInterpreter("a[10].unknown() + 5")
        interpreter.interpret_expression("a[10].unknown() + 5", {"a": [1, 2, 3]}, allow_recursion=1)

def test_invalid_operator_with_index_and_operator():
    with pytest.raises(ExtractorError):
        interpreter = JSInterpreter("1 + 2[10] + 5")
        interpreter.interpret_expression("1 + 2[10] + 5", {}, allow_recursion=1)


def test_invalid_parentheses_with_index_and_operator():
    with pytest.raises(ExtractorError):
        interpreter = JSInterpreter("(1 + 2[10] + 5")
        interpreter.interpret_expression("(1 + 2[10] + 5", {}, allow_recursion=1)
