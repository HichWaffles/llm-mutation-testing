import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_index_access_with_object_method_and_non_integer_index():
    interpreter = JSInterpreter("obj['method']('arg')")
    local_vars = {'obj': {'method': lambda x: x}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['method']('arg')", local_vars, allow_recursion=1)

def test_index_access_with_object_method_and_negative_index():
    interpreter = JSInterpreter("obj['method'](-1)")
    local_vars = {'obj': {'method': lambda x: x}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['method'](-1)", local_vars, allow_recursion=1)

def test_function_call_with_invalid_argument_type():
    interpreter = JSInterpreter("func(1, 'two')")
    local_vars = {'func': lambda x, y: x + y}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("func(1, 'two')", local_vars, allow_recursion=1)

def test_parentheses_with_invalid_expression():
    interpreter = JSInterpreter("(1 + 2")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(1 + 2", local_vars=None, allow_recursion=1)

def test_parentheses_with_invalid_function_call():
    interpreter = JSInterpreter("(func('arg')")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(func('arg')", local_vars=None, allow_recursion=1)

def test_parentheses_with_invalid_member_access():
    interpreter = JSInterpreter("(obj.method")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(obj.method", local_vars={'obj': {'method': lambda x: x}}, allow_recursion=1)

def test_parentheses_with_invalid_index_access():
    interpreter = JSInterpreter("(obj['index']")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(obj['index']", local_vars={'obj': {'index': 1}}, allow_recursion=1)

def test_parentheses_with_invalid_member_access_and_index_access():
    interpreter = JSInterpreter("(obj.method['index']")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(obj.method['index']", local_vars={'obj': {'method': {'index': 1}}}, allow_recursion=1)

def test_parentheses_with_invalid_member_access_and_function_call():
    interpreter = JSInterpreter("(obj.method('arg')")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(obj.method('arg')", local_vars={'obj': {'method': lambda x: x}}, allow_recursion=1)

def test_parentheses_with_invalid_index_access_and_function_call():
    interpreter = JSInterpreter("(obj['index']('arg')")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(obj['index']('arg')", local_vars={'obj': {'index': lambda x: x}}, allow_recursion=1)

def test_parentheses_with_invalid_member_access_and_index_access_and_function_call():
    interpreter = JSInterpreter("(obj.method['index']('arg')")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("(obj.method['index']('arg')", local_vars={'obj': {'method': {'index': lambda x: x}}}, allow_recursion=1)







def test_assignment_with_invalid_expression():
    interpreter = JSInterpreter("x = 'value'")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = 'value'", local_vars, allow_recursion=1)

def test_function_call_with_invalid_expression():
    interpreter = JSInterpreter("func('arg')")
    local_vars = {'func': lambda x: x}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("func('arg')", local_vars, allow_recursion=1)

def test_member_access_with_invalid_index_type():
    interpreter = JSInterpreter("obj['index']")
    local_vars = {'obj': {'index': 1}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['index']", local_vars, allow_recursion=1)

def test_member_access_with_invalid_index_value_range_string():
    interpreter = JSInterpreter("obj['index']")
    local_vars = {'obj': {'index': 'a'}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['index']", local_vars, allow_recursion=1)

def test_member_access_with_invalid_index_value_range_none():
    interpreter = JSInterpreter("obj['index']")
    local_vars = {'obj': {'index': None}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['index']", local_vars, allow_recursion=1)

def test_assignment():
    interpreter = JSInterpreter("x = 10")
    local_vars = {}
    interpreter.interpret_expression("x = 10", local_vars, allow_recursion=1)
    assert local_vars['x'] == 10



def test_empty_expression():
    interpreter = JSInterpreter("")
    assert interpreter.interpret_expression("", local_vars=None, allow_recursion=1) is None

def test_function_call_with_invalid_argument_value_type_count_order_value():
    interpreter = JSInterpreter("func(1, 'two', 3)")
    local_vars = {'func': lambda x, y, z: x + y + z}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("func(1, 'two', 3)", local_vars, allow_recursion=1)

def test_operator_precedence_with_unary_operator():
    interpreter = JSInterpreter("-1 + 2")
    assert interpreter.interpret_expression("-1 + 2", local_vars=None, allow_recursion=1) == 1

def test_operator_precedence_with_parentheses_and_modulus():
    interpreter = JSInterpreter("(1 + 2) % 3")
    assert interpreter.interpret_expression("(1 + 2) % 3", local_vars=None, allow_recursion=1) == 0

def test_operator_precedence_with_parentheses_and_bitwise_operators():
    interpreter = JSInterpreter("(1 & 2) | 3")
    assert interpreter.interpret_expression("(1 & 2) | 3", local_vars=None, allow_recursion=1) == 3

def test_operator_precedence_with_parentheses_and_shift_operators():
    interpreter = JSInterpreter("(1 << 2) >> 1")
    assert interpreter.interpret_expression("(1 << 2) >> 1", local_vars=None, allow_recursion=1) == 2

def test_operator_precedence_with_parentheses_and_parentheses():
    interpreter = JSInterpreter("((1 + 2) * 3)")
    assert interpreter.interpret_expression("((1 + 2) * 3)", local_vars=None, allow_recursion=1) == 9





