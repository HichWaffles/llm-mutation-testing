import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError



def test_index_access_with_object_method_and_invalid_index():
    interpreter = JSInterpreter("obj['method']('invalid_index')")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['method']('invalid_index')", {}, True)

def test_index_access_with_object_method_and_non_integer_index():
    interpreter = JSInterpreter("obj['method']('non_integer')")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['method']('non_integer')", {}, True)

def test_index_access_with_object_method_and_negative_index():
    interpreter = JSInterpreter("obj['method'](-1)")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['method'](-1)", {}, True)

def test_function_call_with_nonexistent_function():
    interpreter = JSInterpreter("nonexistent_function()")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("nonexistent_function()", {}, True)

def test_function_call_with_invalid_argument_type():
    interpreter = JSInterpreter("function(1, 'a')")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("function(1, 'a')", {}, True)

def test_parentheses_with_invalid_expression():
    interpreter = JSInterpreter("(1 + 2")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(1 + 2", {}, True)

def test_parentheses_with_invalid_function_call():
    interpreter = JSInterpreter("(function(1, 'a')")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(function(1, 'a')", {}, True)

def test_parentheses_with_invalid_member_access():
    interpreter = JSInterpreter("(obj['invalid_function']")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(obj['invalid_function']", {}, True)

def test_parentheses_with_invalid_index_access():
    interpreter = JSInterpreter("(obj['method']('invalid_index')")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(obj['method']('invalid_index')", {}, True)

def test_parentheses_with_invalid_member_access_and_index_access():
    interpreter = JSInterpreter("(obj['method']('invalid_index')['invalid_function']")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(obj['method']('invalid_index')['invalid_function']", {}, True)

def test_parentheses_with_invalid_member_access_and_function_call():
    interpreter = JSInterpreter("(obj['method']('invalid_index')('invalid_function')")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(obj['method']('invalid_index')('invalid_function')", {}, True)

def test_parentheses_with_invalid_index_access_and_function_call():
    interpreter = JSInterpreter("(obj['method']('invalid_index')('invalid_function')")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(obj['method']('invalid_index')('invalid_function')", {}, True)

def test_parentheses_with_invalid_member_access_and_index_access_and_function_call():
    interpreter = JSInterpreter("(obj['method']('invalid_index')['invalid_function']('invalid_function')")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(obj['method']('invalid_index')['invalid_function']('invalid_function')", {}, True)


def test_operator_precedence_with_parentheses():
    interpreter = JSInterpreter("(1 + 2) * 3")
    assert interpreter.interpret_expression("(1 + 2) * 3", {}, True) == 9

def test_operator_precedence_with_invalid_expression():
    interpreter = JSInterpreter("1 + 2 *")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("1 + 2 *", {}, True)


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






def test_operator_precedence_with_parentheses_and_parentheses_and_parentheses_and_parentheses():
    interpreter = JSInterpreter("((((1 + 2) * 3))")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("((((1 + 2) * 3))", {}, True)

def test_operator_precedence_with_parentheses_and_exponentiation_and_parentheses_and_parentheses_and_parentheses():
    interpreter = JSInterpreter("((((1 + 2) ** 3))")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("((((1 + 2) ** 3))", {}, True)


def test_assignment_with_invalid_expression():
    interpreter = JSInterpreter("x = 1 + 2 *")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = 1 + 2 *", {}, True)

def test_function_call_with_invalid_expression():
    interpreter = JSInterpreter("function(1, 'a')")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("function(1, 'a')", {}, True)

def test_member_access_with_invalid_index_type():
    interpreter = JSInterpreter("obj['method']('non_integer')")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['method']('non_integer')", {}, True)

def test_member_access_with_invalid_index_value_range_string():
    interpreter = JSInterpreter("obj['method']('invalid_index')")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['method']('invalid_index')", {}, True)

def test_member_access_with_invalid_index_value_range_none():
    interpreter = JSInterpreter("obj['method']('invalid_index')")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['method']('invalid_index')", {}, True)

def test_assignment():
    interpreter = JSInterpreter("x = 42")
    assert interpreter.interpret_expression("x = 42", {}, True) == 42



def test_empty_expression():
    interpreter = JSInterpreter("")
    assert interpreter.interpret_expression("", {}, True) is None

def test_function_call_with_invalid_argument_value_type_count_order_value():
    interpreter = JSInterpreter("function(1, 'a')")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("function(1, 'a')", {}, True)
