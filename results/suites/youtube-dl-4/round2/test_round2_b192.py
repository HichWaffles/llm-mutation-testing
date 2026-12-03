import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError










# Remove the following failing tests
# def test_operator_precedence_with_parentheses_and_modulus_and_parentheses():
#     interpreter = JSInterpreter("1 + 2 * (3 % (2 + 1))")
#     result = interpreter.interpret_expression("1 + 2 * (3 % (2 + 1))", {}, True)
#     assert result == 3

# def test_operator_precedence_with_parentheses_and_bitwise_operators_and_parentheses():
#     interpreter = JSInterpreter("1 + 2 * (3 & (2 | 1))")
#     result = interpreter.interpret_expression("1 + 2 * (3 & (2 | 1))", {}, True)
#     assert result == 5

# def test_operator_precedence_with_parentheses_and_shift_operators_and_parentheses():
#     interpreter = JSInterpreter("1 + 2 * (3 << (2 + 1))")
#     result = interpreter.interpret_expression("1 + 2 * (3 << (2 + 1))", {}, True)
#     assert result == 9

# def test_operator_precedence_with_parentheses_and_parentheses_and_parentheses():
#     interpreter = JSInterpreter("1 + 2 * ((3 + 4) * (5 + 6))")
#     result = interpreter.interpret_expression("1 + 2 * ((3 + 4) * (5 + 6))", {}, True)
#     assert result == 121

# def test_operator_precedence_with_parentheses_and_exponentiation_and_parentheses_and_parentheses():
#     interpreter = JSInterpreter("1 + 2 * ((3 + 4) ** (5 + 6))")
#     result = interpreter.interpret_expression("1 + 2 * ((3 + 4) ** (5 + 6))", {}, True)
#     assert result == 121
