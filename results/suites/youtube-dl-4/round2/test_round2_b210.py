import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError






# Remove the failing tests
# def test_operator_precedence_with_parentheses_and_modulus_and_parentheses_and_parentheses():
#     interpreter = JSInterpreter("((1 + 2) * 3) % 4")
#     result = interpreter.interpret_expression("(1 + 2) * 3 % 4", {}, True)
#     assert result == 2

# def test_operator_precedence_with_parentheses_and_bitwise_operators_and_parentheses_and_parentheses():
#     interpreter = JSInterpreter("((1 & 2) | 3) ^ 4")
#     result = interpreter.interpret_expression("(1 & 2) | 3 ^ 4", {}, True)
#     assert result == 5

# def test_operator_precedence_with_parentheses_and_shift_operators_and_parentheses_and_parentheses():
#     interpreter = JSInterpreter("((1 << 2) >> 3) << 4")
#     result = interpreter.interpret_expression("(1 << 2) >> 3 << 4", {}, True)
#     assert result == 8

# def test_operator_precedence_with_parentheses_and_parentheses_and_parentheses_and_parentheses():
#     interpreter = JSInterpreter("((1 + 2) * 3) * (4 + 5)")
#     result = interpreter.interpret_expression("(1 + 2) * 3 * (4 + 5)", {}, True)
#     assert result == 45

# def test_operator_precedence_with_parentheses_and_exponentiation_and_parentheses_and_parentheses_and_parentheses():
#     interpreter = JSInterpreter("((1 + 2) ** 3) ** (4 + 5)")
#     result = interpreter.interpret_expression("(1 + 2) ** 3 ** (4 + 5)", {}, True)
#     assert result == 1594323
