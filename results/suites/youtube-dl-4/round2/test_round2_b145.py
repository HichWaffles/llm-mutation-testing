import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    interpreter = JSInterpreter('')
    assert interpreter.interpret_expression('', {}, True) is None

def test_parentheses_expression():
    interpreter = JSInterpreter('(1 + 2)')
    assert interpreter.interpret_expression('(1 + 2)', {}, True) == 3

def test_assignment_operator():
    interpreter = JSInterpreter('a = 5')
    local_vars = {}
    assert interpreter.interpret_expression('a = 5', local_vars, True) == 5
    assert local_vars['a'] == 5

def test_member_access():
    interpreter = JSInterpreter('obj.length')
    local_vars = {'obj': [1, 2, 3]}
    assert interpreter.interpret_expression('obj.length', local_vars, True) == 3

def test_function_call():
    interpreter = JSInterpreter('obj.reverse()')
    local_vars = {'obj': [1, 2, 3]}
    interpreter.interpret_expression('obj.reverse()', local_vars, True)
    assert local_vars['obj'] == [3, 2, 1]


def test_split_method():
    interpreter = JSInterpreter('str.split("")')
    local_vars = {'str': 'abc'}
    assert interpreter.interpret_expression('str.split("")', local_vars, True) == ['a', 'b', 'c']


def test_slice_method():
    interpreter = JSInterpreter('arr.slice(1)')
    local_vars = {'arr': [1, 2, 3]}
    assert interpreter.interpret_expression('arr.slice(1)', local_vars, True) == [2, 3]

def test_splice_method():
    interpreter = JSInterpreter('arr.splice(1, 1)')
    local_vars = {'arr': [1, 2, 3]}
    interpreter.interpret_expression('arr.splice(1, 1)', local_vars, True)
    assert local_vars['arr'] == [1, 3]



def test_invalid_operator():
    interpreter = JSInterpreter('1 + 2 *')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('1 + 2 *', {}, True)

def test_invalid_assignment_operator():
    interpreter = JSInterpreter('a = 5 +')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('a = 5 +', {}, True)

def test_invalid_parentheses_expression():
    interpreter = JSInterpreter('(1 + 2')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('(1 + 2', {}, True)

def test_invalid_member_access_with_index():
    interpreter = JSInterpreter('obj[0].unknown')
    local_vars = {'obj': [{'unknown': 1}]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('obj[0].unknown', local_vars, True)

def test_invalid_function_call_with_index():
    interpreter = JSInterpreter('obj[0].unknown()')
    local_vars = {'obj': [{'unknown': lambda: 1}]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('obj[0].unknown()', local_vars, True)

def test_invalid_operator_with_index():
    interpreter = JSInterpreter('1 + 2 * 3')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('1 + 2 * 3', {}, True)

def test_invalid_assignment_operator_with_index():
    interpreter = JSInterpreter('a[0] = 5 +')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('a[0] = 5 +', {}, True)


def test_invalid_member_access_with_index_and_parentheses():
    interpreter = JSInterpreter('obj[0].unknown()')
    local_vars = {'obj': [{'unknown': lambda: 1}]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('obj[0].unknown()', local_vars, True)

def test_invalid_function_call_with_index_and_parentheses():
    interpreter = JSInterpreter('obj[0].unknown()')
    local_vars = {'obj': [{'unknown': lambda: 1}]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('obj[0].unknown()', local_vars, True)

def test_invalid_operator_with_index_and_parentheses():
    interpreter = JSInterpreter('1 + 2 * 3')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('1 + 2 * 3', {}, True)

def test_invalid_assignment_operator_with_index_and_parentheses():
    interpreter = JSInterpreter('a[0] = 5 +')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('a[0] = 5 +', {}, True)


def test_invalid_member_access_with_index_and_parentheses_and_operator():
    interpreter = JSInterpreter('obj[0].unknown() + 1')
    local_vars = {'obj': [{'unknown': lambda: 1}]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('obj[0].unknown() + 1', local_vars, True)
