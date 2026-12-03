import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError




def test_parentheses_with_invalid_member_access_and_index_access():
    interpreter = JSInterpreter("(nonexistentObject.nonexistentMethod()[0])")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(nonexistentObject.nonexistentMethod()[0])", {}, True)

def test_parentheses_with_invalid_member_access_and_function_call():
    interpreter = JSInterpreter("(nonexistentObject.nonexistentMethod(nonexistentFunction())")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(nonexistentObject.nonexistentMethod(nonexistentFunction())", {}, True)


def test_parentheses_with_invalid_member_access_and_index_access_and_function_call():
    interpreter = JSInterpreter("(nonexistentObject.nonexistentMethod()[nonexistentFunction()])")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(nonexistentObject.nonexistentMethod()[nonexistentFunction()])", {}, True)


def test_operator_precedence_with_parentheses():
    interpreter = JSInterpreter("(1 + 2) * 3")
    assert interpreter.interpret_expression("(1 + 2) * 3", {}, True) == 9

def test_operator_precedence_with_invalid_expression():
    interpreter = JSInterpreter("1 + 2 * 3 +")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("1 + 2 * 3 +", {}, True)

def test_method_calls_on_objects():
    interpreter = JSInterpreter("obj['method']()")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['method']()", {}, True)

def test_operator_precedence_with_unary_operator():
    interpreter = JSInterpreter("-1 + 2")
    assert interpreter.interpret_expression("-1 + 2", {}, True) == 1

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




def test_operator_precedence_with_parentheses_and_parentheses_and_parentheses():
    interpreter = JSInterpreter("(((1 + 2) * 3))")
    assert interpreter.interpret_expression("(((1 + 2) * 3))", {}, True) == 9



def test_assignment_with_invalid_expression():
    interpreter = JSInterpreter("a = 1 + 2 * 3 +")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("a = 1 + 2 * 3 +", {}, True)

def test_function_call_with_invalid_expression():
    interpreter = JSInterpreter("func(1 + 2 * 3 +")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("func(1 + 2 * 3 +", {}, True)




def test_member_access_with_non_list_object():
    interpreter = JSInterpreter("obj['method']()")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['method']()", {}, True)
