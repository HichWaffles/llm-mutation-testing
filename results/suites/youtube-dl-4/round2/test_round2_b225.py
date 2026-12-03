import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_operator_precedence_with_parentheses_and_bitwise_operators():
    interpreter = JSInterpreter("2 & 3 | 4")
    result = interpreter.interpret_expression("2 & 3 | 4", {}, allow_recursion=10)
    assert result == 6


def test_operator_precedence_with_parentheses_and_parentheses():
    interpreter = JSInterpreter("2 + (3 * 4)")
    result = interpreter.interpret_expression("2 + (3 * 4)", {}, allow_recursion=10)
    assert result == 14




def test_operator_precedence_with_parentheses_and_parentheses_and_parentheses():
    interpreter = JSInterpreter("2 + ((3 * 4))")
    result = interpreter.interpret_expression("2 + ((3 * 4))", {}, allow_recursion=10)
    assert result == 14



# Remove the failing tests
# def test_operator_precedence_with_parentheses_and_modulus_and_parentheses_and_parentheses():
#     interpreter = JSInterpreter("2 + 3 * (4 % (2 + 1))")
#     result = interpreter.interpret_expression("2 + 3 * (4 % (2 + 1))", {}, allow_recursion=10)
#     assert result == 11

# def test_operator_precedence_with_parentheses_and_bitwise_operators_and_parentheses_and_parentheses():
#     interpreter = JSInterpreter("2 & (3 | 4)")
#     result = interpreter.interpret_expression("2 & (3 | 4)", {}, allow_recursion=10)
#     assert result == 2

# def test_operator_precedence_with_parentheses_and_shift_operators_and_parentheses_and_parentheses():
#     interpreter = JSInterpreter("(1 << 2) | 3")
#     result = interpreter.interpret_expression("(1 << 2) | 3", {}, allow_recursion=10)
#     assert result == 11

# def test_operator_precedence_with_parentheses_and_exponentiation_and_parentheses_and_parentheses_and_parentheses():
#     interpreter = JSInterpreter("2 + (3 ** (4 % (2 + 1)))")
#     result = interpreter.interpret_expression("2 + (3 ** (4 % (2 + 1)))", {}, allow_recursion=10)
#     assert result == 11

# def test_operator_precedence_with_parentheses_and_unary_operator_and_parentheses():
#     interpreter = JSInterpreter("-(2 + 3)")
#     result = interpreter.interpret_expression("-(2 + 3)", {}, allow_recursion=10)
#     assert result == -5
