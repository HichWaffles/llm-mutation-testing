import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_operator_precedence_with_parentheses():
    interpreter = JSInterpreter("")
    local_vars = {}
    assert interpreter.interpret_expression("(1 + 2) * 3", local_vars, allow_recursion=1) == 9

def test_operator_precedence_with_unary_operator():
    interpreter = JSInterpreter("")
    local_vars = {}
    assert interpreter.interpret_expression("-1 + 2", local_vars, allow_recursion=1) == 1












def test_operator_precedence_with_parentheses_and_modulus():
    interpreter = JSInterpreter("")
    local_vars = {}
    assert interpreter.interpret_expression("(10 % 3) + 1", local_vars, allow_recursion=1) == 2

def test_operator_precedence_with_parentheses_and_bitwise_operators():
    interpreter = JSInterpreter("")
    local_vars = {}
    assert interpreter.interpret_expression("(2 & 3) | 1", local_vars, allow_recursion=1) == 3

def test_operator_precedence_with_parentheses_and_shift_operators():
    interpreter = JSInterpreter("")
    local_vars = {}
    assert interpreter.interpret_expression("(1 << 2) + 1", local_vars, allow_recursion=1) == 5






def test_operator_precedence_with_parentheses_and_parentheses():
    interpreter = JSInterpreter("")
    local_vars = {}
    assert interpreter.interpret_expression("((1 + 2) * 3)", local_vars, allow_recursion=1) == 9



def test_operator_precedence_with_parentheses_and_modulus_and_parentheses():
    interpreter = JSInterpreter("")
    local_vars = {}
    assert interpreter.interpret_expression("((10 % 3) + 1)", local_vars, allow_recursion=1) == 2

def test_operator_precedence_with_parentheses_and_bitwise_operators_and_parentheses():
    interpreter = JSInterpreter("")
    local_vars = {}
    assert interpreter.interpret_expression("((2 & 3) | 1)", local_vars, allow_recursion=1) == 3

def test_operator_precedence_with_parentheses_and_shift_operators_and_parentheses():
    interpreter = JSInterpreter("")
    local_vars = {}
    assert interpreter.interpret_expression("((1 << 2) + 1)", local_vars, allow_recursion=1) == 5






def test_operator_precedence_with_parentheses_and_parentheses_and_parentheses():
    interpreter = JSInterpreter("")
    local_vars = {}
    assert interpreter.interpret_expression("(((1 + 2) * 3))", local_vars, allow_recursion=1) == 9


def test_operator_precedence_with_parentheses_and_exponentiation_and_parentheses_and_parentheses():
    interpreter = JSInterpreter("")
    local_vars = {}
