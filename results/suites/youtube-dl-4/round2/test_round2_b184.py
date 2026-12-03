import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError



def test_parentheses_with_invalid_expression():
    interpreter = JSInterpreter('function foo(a) { return a; }')
    with pytest.raises(ExtractorError) as exc_info:
        interpreter.interpret_expression('(1 + 2', {}, allow_recursion=10)
    assert 'Premature end of parens' in str(exc_info.value)

def test_parentheses_with_invalid_function_call():
    interpreter = JSInterpreter('function foo(a) { return a; }')
    with pytest.raises(ExtractorError) as exc_info:
        interpreter.interpret_expression('(foo(1, 2)', {}, allow_recursion=10)
    assert 'Premature end of parens' in str(exc_info.value)





def test_parentheses_with_invalid_index_access_and_function_call():
    interpreter = JSInterpreter('function foo(a) { return a; }')
    with pytest.raises(ExtractorError) as exc_info:
        interpreter.interpret_expression('(foo[1]())', {}, allow_recursion=10)
    assert 'Unsupported JS expression' in str(exc_info.value)


def test_operator_precedence():
    interpreter = JSInterpreter('function foo(a) { return a; }')
    result = interpreter.interpret_expression('1 + 2 * 3', {}, allow_recursion=10)
    assert result == 7

def test_operator_precedence_with_parentheses():
    interpreter = JSInterpreter('function foo(a) { return a; }')
    result = interpreter.interpret_expression('(1 + 2) * 3', {}, allow_recursion=10)
    assert result == 9

def test_operator_precedence_with_invalid_expression():
    interpreter = JSInterpreter('function foo(a) { return a; }')
    with pytest.raises(ExtractorError) as exc_info:
        interpreter.interpret_expression('1 + 2 *', {}, allow_recursion=10)
    assert 'Unsupported JS expression' in str(exc_info.value)



def test_operator_precedence_with_parentheses_and_modulus():
    interpreter = JSInterpreter('function foo(a) { return a; }')
    result = interpreter.interpret_expression('(1 + 2) % 3', {}, allow_recursion=10)
    assert result == 0

def test_operator_precedence_with_parentheses_and_bitwise_operators():
    interpreter = JSInterpreter('function foo(a) { return a; }')
    result = interpreter.interpret_expression('(1 + 2) & 3', {}, allow_recursion=10)
    assert result == 3


def test_operator_precedence_with_parentheses_and_parentheses():
    interpreter = JSInterpreter('function foo(a) { return a; }')
    result = interpreter.interpret_expression('((1 + 2) + 3)', {}, allow_recursion=10)
    assert result == 6

def test_operator_precedence_with_parentheses_and_modulus_and_parentheses():
    interpreter = JSInterpreter('function foo(a) { return a; }')
    result = interpreter.interpret_expression('(1 + (2 % 3))', {}, allow_recursion=10)
    assert result == 3



def test_operator_precedence_with_parentheses_and_parentheses_and_parentheses():
    interpreter = JSInterpreter('function foo(a) { return a; }')
    result = interpreter.interpret_expression('(((1 + 2) + 3))', {}, allow_recursion=10)
    assert result == 6



def test_assignment_with_invalid_expression():
    interpreter = JSInterpreter('function foo(a) { return a; }')
    with pytest.raises(ExtractorError) as exc_info:
        interpreter.interpret_expression('a = 1 + 2 *', {}, allow_recursion=10)
    assert 'Unsupported JS expression' in str(exc_info.value)

def test_function_call_with_invalid_expression():
    interpreter = JSInterpreter('function foo(a) { return a; }')
    with pytest.raises(ExtractorError) as exc_info:
        interpreter.interpret_expression('foo(1 + 2 *', {}, allow_recursion=10)
    assert 'Unsupported JS expression' in str(exc_info.value)




def test_assignment():
    interpreter = JSInterpreter('function foo(a) { return a; }')
    result = interpreter.interpret_expression('a = 1', {}, allow_recursion=10)
    assert result == 1

def test_parentheses_with_valid_function_call_and_object_method():
    interpreter = JSInterpreter('function foo(a) { return a; }')
    with pytest.raises(ExtractorError) as exc_info:
        interpreter.interpret_expression('(foo(1).toString())', {}, allow_recursion=10)
    assert 'Unsupported JS expression' in str(exc_info.value)

def test_member_access():
    interpreter = JSInterpreter('function foo(a) { return a; }')
