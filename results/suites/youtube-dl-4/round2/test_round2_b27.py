import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_assignment_with_invalid_expression():
    interpreter = JSInterpreter('')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('a = 1 +', local_vars, allow_recursion=True)







def test_assignment_with_invalid_expression():
    interpreter = JSInterpreter('')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('a = 1 +', local_vars, allow_recursion=True)


def test_member_access_with_valid_length_method():
    interpreter = JSInterpreter('')
    local_vars = {'a': [1, 2, 3]}
    result = interpreter.interpret_expression('a.length', local_vars, allow_recursion=True)
    assert result == 3


def test_index_access_with_function_call():
    interpreter = JSInterpreter('')
    local_vars = {'a': [1, 2, 3]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('a.push(1)[0]', local_vars, allow_recursion=True)

def test_index_access_with_invalid_function_name():
    interpreter = JSInterpreter('')
    local_vars = {'a': []}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('a.push(1)[0]', local_vars, allow_recursion=True)


def test_index_access_with_object_method_and_invalid_index():
    interpreter = JSInterpreter('')
    local_vars = {'a': [1, 2, 3]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('a.slice(1)[3]', local_vars, allow_recursion=True)

def test_index_access_with_object_method_and_non_integer_index():
    interpreter = JSInterpreter('')
    local_vars = {'a': [1, 2, 3]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('a.slice(1)["1"]', local_vars, allow_recursion=True)


def test_function_call_with_nonexistent_function():
    interpreter = JSInterpreter('')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('nonexistent_function()', local_vars, allow_recursion=True)


def test_parentheses_with_invalid_expression():
    interpreter = JSInterpreter('')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(1 +', local_vars, allow_recursion=True)

def test_parentheses_with_invalid_function_call():
    interpreter = JSInterpreter('')
    local_vars = {'a': []}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(a.push(1)', local_vars, allow_recursion=True)

def test_parentheses_with_invalid_member_access():
    interpreter = JSInterpreter('')
    local_vars = {'a': []}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(a.push(1).length', local_vars, allow_recursion=True)

def test_parentheses_with_invalid_index_access():
    interpreter = JSInterpreter('')
    local_vars = {'a': []}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(a.push(1)[0]', local_vars, allow_recursion=True)

def test_parentheses_with_invalid_member_access_and_index_access():
    interpreter = JSInterpreter('')
    local_vars = {'a': []}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(a.push(1).length)[0]', local_vars, allow_recursion=True)

def test_parentheses_with_invalid_member_access_and_function_call():
    interpreter = JSInterpreter('')
    local_vars = {'a': []}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(a.push(1).length.toString())', local_vars, allow_recursion=True)

def test_parentheses_with_invalid_index_access_and_function_call():
    interpreter = JSInterpreter('')
    local_vars = {'a': []}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(a.push(1)[0].toString())', local_vars, allow_recursion=True)

def test_parentheses_with_invalid_member_access_and_index_access_and_function_call():
    interpreter = JSInterpreter('')
    local_vars = {'a': []}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(a.push(1).length)[0].toString()', local_vars, allow_recursion=True)


def test_operator_precedence_with_parentheses():
    interpreter = JSInterpreter('')
    local_vars = {}
    result = interpreter.interpret_expression('(1 + 2) * 3', local_vars, allow_recursion=True)
    assert result == 9

def test_operator_precedence_with_invalid_expression():
    interpreter = JSInterpreter('')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('1 + 2 *', local_vars, allow_recursion=True)

def test_method_calls_on_objects():
    interpreter = JSInterpreter('')
    local_vars = {'a': [1, 2, 3]}
    result = interpreter.interpret_expression('a.reverse()', local_vars, allow_recursion=True)
    assert local_vars['a'] == [3, 2, 1]

def test_operator_precedence_with_parentheses_and_modulus():
    interpreter = JSInterpreter('')
    local_vars = {}
    result = interpreter.interpret_expression('(1 + 2) % 3', local_vars, allow_recursion=True)
    assert result == 0

def test_operator_precedence_with_parentheses_and_bitwise_operators():
    interpreter = JSInterpreter('')
    local_vars = {}
    result = interpreter.interpret_expression('(1 + 2) & 3', local_vars, allow_recursion=True)
    assert result == 3

def test_operator_precedence_with_parentheses_and_shift_operators():
    interpreter = JSInterpreter('')
    local_vars = {}
    result = interpreter.interpret_expression('(1 + 2) << 1', local_vars, allow_recursion=True)
    assert result == 6

def test_operator_precedence_with_parentheses_and_parentheses():
    interpreter = JSInterpreter('')
    local_vars = {}
    result = interpreter.interpret_expression('((1 + 2) * 3)', local_vars, allow_recursion=True)
    assert result == 9

def test_operator_precedence_with_parentheses_and_modulus_and_parentheses():
    interpreter = JSInterpreter('')
    local_vars = {}
    result = interpreter.interpret_expression('((1 + 2) % 3)', local_vars, allow_recursion=True)
    assert result == 0

def test_operator_precedence_with_parentheses_and_bitwise_operators_and_parentheses():
    interpreter = JSInterpreter('')
    local_vars = {}
    result = interpreter.interpret_expression('((1 + 2) & 3)', local_vars, allow_recursion=True)
    assert result == 3

def test_operator_precedence_with_parentheses_and_shift_operators_and_parentheses():
    interpreter = JSInterpreter('')
    local_vars = {}
    result = interpreter.interpret_expression('((1 + 2) << 1)', local_vars, allow_recursion=True)
    assert result == 6

def test_operator_precedence_with_parentheses_and_parentheses_and_parentheses():
    interpreter = JSInterpreter('')
    local_vars = {}
    result = interpreter.interpret_expression('(((1 + 2) * 3))', local_vars, allow_recursion=True)
    assert result == 9


def test_operator_precedence_with_parentheses():
    interpreter = JSInterpreter('')
    local_vars = {}
    result = interpreter.interpret_expression('(1 + 2) * 3', local_vars, allow_recursion=True)
    assert result == 9

def test_valid_member_access():
    interpreter = JSInterpreter('')
    local_vars = {'a': {'b': 1}}
    result = interpreter.interpret_expression('a.b', local_vars, allow_recursion=True)
    assert result == 1

def test_assignment_with_invalid_expression():
    interpreter = JSInterpreter('')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('a = 1 +', local_vars, allow_recursion=True)





def test_assignment():
    interpreter = JSInterpreter('')
    local_vars = {}
    interpreter.interpret_expression('a = 1', local_vars, allow_recursion=True)
    assert local_vars['a'] == 1


def test_member_access():
    interpreter = JSInterpreter('')
    local_vars = {'a': {'b': 1}}
    result = interpreter.interpret_expression('a.b', local_vars, allow_recursion=True)
    assert result == 1

def test_empty_expression():
    interpreter = JSInterpreter('')
    local_vars = {}
    result = interpreter.interpret_expression('', local_vars, allow_recursion=True)
    assert result is None

def test_parentheses_with_invalid_expression():
    interpreter = JSInterpreter('')
    local_vars = {}
