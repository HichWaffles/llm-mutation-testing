import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('', {}, allow_recursion=True) is None

def test_parentheses_simple():
    interpreter = JSInterpreter('(1 + 2)')
    assert interpreter.interpret_expression('(1 + 2)', {}, allow_recursion=True) == 3

def test_parentheses_nested():
    interpreter = JSInterpreter('((1 + 2) * 3)')
    assert interpreter.interpret_expression('((1 + 2) * 3)', {}, allow_recursion=True) == 9


def test_assignment_simple():
    interpreter = JSInterpreter('x = 10')
    assert interpreter.interpret_expression('x = 10', {}, allow_recursion=True) == 10

def test_assignment_with_index():
    interpreter = JSInterpreter('x[1] = 20')
    local_vars = {'x': [10, 0]}
    assert interpreter.interpret_expression('x[1] = 20', local_vars, allow_recursion=True) == 20
    assert local_vars['x'] == [10, 20]

def test_member_access():
    interpreter = JSInterpreter('x.length')
    local_vars = {'x': [10, 20, 30]}
    assert interpreter.interpret_expression('x.length', local_vars, allow_recursion=True) == 3



def test_function_call_invalid():
    interpreter = JSInterpreter('x(1, 2)')
    local_vars = {'x': 10}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('x(1, 2)', local_vars, allow_recursion=True)

def test_variable_access():
    interpreter = JSInterpreter('x')
    local_vars = {'x': 10}
    assert interpreter.interpret_expression('x', local_vars, allow_recursion=True) == 10



def test_json_loads_invalid():
    interpreter = JSInterpreter('"10')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('"10', {}, allow_recursion=True)

def test_member_access_split():
    interpreter = JSInterpreter('x.split("")')
    local_vars = {'x': 'abc'}
    assert interpreter.interpret_expression('x.split("")', local_vars, allow_recursion=True) == ['a', 'b', 'c']


def test_member_access_reverse():
    interpreter = JSInterpreter('x.reverse()')
    local_vars = {'x': [1, 2, 3]}
    interpreter.interpret_expression('x.reverse()', local_vars, allow_recursion=True)
    assert local_vars['x'] == [3, 2, 1]


def test_member_access_splice():
    interpreter = JSInterpreter('x.splice(1, 2)')
    local_vars = {'x': [1, 2, 3, 4]}
    result = interpreter.interpret_expression('x.splice(1, 2)', local_vars, allow_recursion=True)
    assert result == [2, 3]
    assert local_vars['x'] == [1, 4]

def test_operator_add():
    interpreter = JSInterpreter('1 + 2')
    assert interpreter.interpret_expression('1 + 2', {}, allow_recursion=True) == 3

def test_operator_sub():
    interpreter = JSInterpreter('5 - 3')
    assert interpreter.interpret_expression('5 - 3', {}, allow_recursion=True) == 2

def test_operator_mul():
    interpreter = JSInterpreter('2 * 3')
    assert interpreter.interpret_expression('2 * 3', {}, allow_recursion=True) == 6

def test_operator_div():
    interpreter = JSInterpreter('10 / 2')
    assert interpreter.interpret_expression('10 / 2', {}, allow_recursion=True) == 5

def test_operator_mod():
    interpreter = JSInterpreter('10 % 3')
    assert interpreter.interpret_expression('10 % 3', {}, allow_recursion=True) == 1




def test_operator_lshift():
    interpreter = JSInterpreter('2 << 1')
    assert interpreter.interpret_expression('2 << 1', {}, allow_recursion=True) == 4

def test_operator_rshift():
    interpreter = JSInterpreter('8 >> 1')
    assert interpreter.interpret_expression('8 >> 1', {}, allow_recursion=True) == 4















def test_operator_len_invalid():
    interpreter = JSInterpreter('len(1)')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('len(1)', {}, allow_recursion=True)





