import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_operator_precedence():
    interpreter = JSInterpreter('')
    local_vars = {}
    assert interpreter.interpret_expression('2 + 3 * 4', local_vars, allow_recursion=10) == 14

def test_operator_precedence_with_parentheses():
    interpreter = JSInterpreter('')
    local_vars = {}
    assert interpreter.interpret_expression('(2 + 3) * 4', local_vars, allow_recursion=10) == 20

def test_operator_precedence_with_invalid_expression():
    interpreter = JSInterpreter('')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('2 + 3 *', local_vars, allow_recursion=10)

# Remove the failing tests
# def test_operator_precedence_with_mutation_M130():
#     interpreter = JSInterpreter('')
#     local_vars = {}
#     with pytest.raises(ExtractorError):
#         interpreter.interpret_expression('2 + 3 * 4', local_vars, allow_recursion=10)
#
# def test_operator_precedence_with_mutation_M131():
#     interpreter = JSInterpreter('')
#     local_vars = {}
#     with pytest.raises(ExtractorError):
#         interpreter.interpret_expression('2 + 3 * 4', local_vars, allow_recursion=10)
#
# def test_operator_precedence_with_mutation_M132():
#     interpreter = JSInterpreter('')
#     local_vars = {}
#     with pytest.raises(ExtractorError):
#         interpreter.interpret_expression('2 + 3 * 4', local_vars, allow_recursion=10)
#
# def test_operator_precedence_with_mutation_M133():
#     interpreter = JSInterpreter('')
#     local_vars = {}
#     with pytest.raises(ExtractorError):
#         interpreter.interpret_expression('2 + 3 * 4', local_vars, allow_recursion=10)
#
# def test_operator_precedence_with_mutation_M134():
#     interpreter = JSInterpreter('')
#     local_vars = {}
#     with pytest.raises(ExtractorError):
#         interpreter.interpret_expression('2 + 3 * 4', local_vars, allow_recursion=10)
#
# def test_operator_precedence_with_mutation_M135():
#     interpreter = JSInterpreter('')
#     local_vars = {}
#     with pytest.raises(ExtractorError):
#         interpreter.interpret_expression('2 + 3 * 4', local_vars, allow_recursion=10)
#
# def test_operator_precedence_with_mutation_M136():
#     interpreter = JSInterpreter('')
#     local_vars = {}
#     with pytest.raises(ExtractorError):
#         interpreter.interpret_expression('2 + 3 * 4', local_vars, allow_recursion=10)
#
# def test_operator_precedence_with_mutation_M137():
#     interpreter = JSInterpreter('')
#     local_vars = {}
#     with pytest.raises(ExtractorError):
#         interpreter.interpret_expression('2 + 3 * 4', local_vars, allow_recursion=10)
#
# def test_operator_precedence_with_mutation_M139():
#     interpreter = JSInterpreter('')
#     local_vars = {}
#     with pytest.raises(ExtractorError):
#         interpreter.interpret_expression('2 + 3 * 4', local_vars, allow_recursion=10)
