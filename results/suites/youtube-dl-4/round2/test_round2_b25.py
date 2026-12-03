import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_assignment_with_invalid_expression():
    interpreter = JSInterpreter('')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('a = 1 +', local_vars, allow_recursion=1)




def test_member_access_with_valid_length_method():
    interpreter = JSInterpreter('')
    local_vars = {'a': [1, 2, 3]}
    assert interpreter.interpret_expression('a.length', local_vars, allow_recursion=1) == 3

def test_function_call_with_extra_arguments_error_message():
    interpreter = JSInterpreter('')
    local_vars = {'a': lambda x: x}
    with pytest.raises(ExtractorError) as exc_info:
        interpreter.interpret_expression('a(1, 2)', local_vars, allow_recursion=1)
    assert 'Unsupported JS expression' in str(exc_info.value)

def test_index_access_with_function_call():
    interpreter = JSInterpreter('')
    local_vars = {'a': lambda x: x, 'b': 1}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('a(b)', local_vars, allow_recursion=1)






def test_function_call_with_nonexistent_function():
    interpreter = JSInterpreter('')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('bogus()', local_vars, allow_recursion=1)

def test_function_call_with_invalid_argument_type():
    interpreter = JSInterpreter('')
    local_vars = {'a': lambda x: x}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('a("a")', local_vars, allow_recursion=1)

def test_parentheses_with_invalid_expression():
    interpreter = JSInterpreter('')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(1 +', local_vars, allow_recursion=1)

def test_parentheses_with_invalid_function_call():
    interpreter = JSInterpreter('')
    local_vars = {'a': lambda x: x}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(a(1', local_vars, allow_recursion=1)



def test_parentheses_with_invalid_member_access_and_index_access():
    interpreter = JSInterpreter('')
    local_vars = {'a': {'b': lambda x: x}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(a.b(1)[2])', local_vars, allow_recursion=1)

def test_parentheses_with_invalid_member_access_and_function_call():
    interpreter = JSInterpreter('')
    local_vars = {'a': {'b': lambda x: x}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(a.b(1)())', local_vars, allow_recursion=1)

def test_parentheses_with_invalid_index_access_and_function_call():
    interpreter = JSInterpreter('')
    local_vars = {'a': [1, 2, 3]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(a[1]())', local_vars, allow_recursion=1)

def test_parentheses_with_invalid_member_access_and_index_access_and_function_call():
    interpreter = JSInterpreter('')
    local_vars = {'a': {'b': lambda x: x}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(a.b(1)[2]())', local_vars, allow_recursion=1)


def test_operator_precedence_with_parentheses():
    interpreter = JSInterpreter('')
    local_vars = {}
    assert interpreter.interpret_expression('(1 + 2) * 3', local_vars, allow_recursion=1) == 9

def test_operator_precedence_with_invalid_expression():
    interpreter = JSInterpreter('')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('1 + 2 *', local_vars, allow_recursion=1)


def test_operator_precedence_with_parentheses_and_modulus():
    interpreter = JSInterpreter('')
    local_vars = {}
