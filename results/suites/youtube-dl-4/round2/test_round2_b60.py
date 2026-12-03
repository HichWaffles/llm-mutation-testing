import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_parentheses_with_invalid_function_call():
    interpreter = JSInterpreter("()")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("someFunction()", {}, True)



def test_parentheses_with_invalid_member_access_and_index_access():
    interpreter = JSInterpreter("()")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("someObject.someMethod()[0]", {}, True)

def test_parentheses_with_invalid_member_access_and_function_call():
    interpreter = JSInterpreter("()")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("someObject.someMethod()()", {}, True)

def test_parentheses_with_invalid_index_access_and_function_call():
    interpreter = JSInterpreter("()")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("someObject[0]()", {}, True)

def test_parentheses_with_invalid_member_access_and_index_access_and_function_call():
    interpreter = JSInterpreter("()")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("someObject.someMethod()[0]()", {}, True)


def test_operator_precedence_with_parentheses():
    interpreter = JSInterpreter("(1 + 2) * 3")
    assert interpreter.interpret_expression("(1 + 2) * 3", {}, True) == 9

def test_operator_precedence_with_invalid_expression():
    interpreter = JSInterpreter("1 + 2 * 3 +")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("1 + 2 * 3 +", {}, True)


def test_operator_precedence_with_parentheses_and_modulus():
    interpreter = JSInterpreter("(1 + 2) % 3")
    assert interpreter.interpret_expression("(1 + 2) % 3", {}, True) == 0

def test_operator_precedence_with_parentheses_and_bitwise_operators():
    interpreter = JSInterpreter("(1 + 2) & 3")
    assert interpreter.interpret_expression("(1 + 2) & 3", {}, True) == 3

def test_operator_precedence_with_parentheses_and_shift_operators():
    interpreter = JSInterpreter("(1 + 2) << 3")
    assert interpreter.interpret_expression("(1 + 2) << 3", {}, True) == 24

def test_operator_precedence_with_parentheses_and_parentheses():
    interpreter = JSInterpreter("((1 + 2) * 3)")
    assert interpreter.interpret_expression("((1 + 2) * 3)", {}, True) == 9

def test_operator_precedence_with_parentheses_and_modulus_and_parentheses():
    interpreter = JSInterpreter("((1 + 2) % 3)")
    assert interpreter.interpret_expression("((1 + 2) % 3)", {}, True) == 0

def test_operator_precedence_with_parentheses_and_bitwise_operators_and_parentheses():
    interpreter = JSInterpreter("((1 + 2) & 3)")
    assert interpreter.interpret_expression("((1 + 2) & 3)", {}, True) == 3

def test_operator_precedence_with_parentheses_and_shift_operators_and_parentheses():
    interpreter = JSInterpreter("((1 + 2) << 3)")
    assert interpreter.interpret_expression("((1 + 2) << 3)", {}, True) == 24

def test_operator_precedence_with_parentheses_and_parentheses_and_parentheses():
    interpreter = JSInterpreter("(((1 + 2) * 3))")
    assert interpreter.interpret_expression("(((1 + 2) * 3))", {}, True) == 9


def test_operator_precedence_with_parentheses_and_unary_operator():
    interpreter = JSInterpreter("(1 + 2) - 3")
    assert interpreter.interpret_expression("(1 + 2) - 3", {}, True) == 0


def test_assignment_with_invalid_expression():
    interpreter = JSInterpreter("someVariable = 1 + 2 * 3 +")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("someVariable = 1 + 2 * 3 +", {}, True)

def test_function_call_with_invalid_expression():
    interpreter = JSInterpreter("someFunction(1 + 2 * 3 +")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("someFunction(1 + 2 * 3 +", {}, True)






