import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_index_access_with_invalid_recursion_depth():
    interpreter = JSInterpreter("obj['key']")
    local_vars = {'obj': {'key': 'value'}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['key']", local_vars, 0)

def test_index_access_with_negative_recursion_depth():
    interpreter = JSInterpreter("obj['key']")
    local_vars = {'obj': {'key': 'value'}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['key']", local_vars, -1)

def test_index_access_with_non_integer_recursion_depth():
    interpreter = JSInterpreter("obj['key']")
    local_vars = {'obj': {'key': 'value'}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['key']", local_vars, 1.5)

def test_index_access_with_zero_recursion_depth():
    interpreter = JSInterpreter("obj['key']")
    local_vars = {'obj': {'key': 'value'}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['key']", local_vars, 0)

def test_index_access_with_one_recursion_depth():
    interpreter = JSInterpreter("obj['key']")
    local_vars = {'obj': {'key': 'value'}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['key']", local_vars, 1)

def test_index_access_with_two_recursion_depth():
    interpreter = JSInterpreter("obj['key']")
    local_vars = {'obj': {'key': 'value'}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['key']", local_vars, 2)

def test_index_access_with_three_recursion_depth():
    interpreter = JSInterpreter("obj['key']")
    local_vars = {'obj': {'key': 'value'}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['key']", local_vars, 3)

def test_index_access_with_four_recursion_depth():
    interpreter = JSInterpreter("obj['key']")
    local_vars = {'obj': {'key': 'value'}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['key']", local_vars, 4)

def test_index_access_with_five_recursion_depth():
    interpreter = JSInterpreter("obj['key']")
    local_vars = {'obj': {'key': 'value'}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['key']", local_vars, 5)

def test_index_access_with_six_recursion_depth():
    interpreter = JSInterpreter("obj['key']")
    local_vars = {'obj': {'key': 'value'}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['key']", local_vars, 6)

def test_index_access_with_seven_recursion_depth():
    interpreter = JSInterpreter("obj['key']")
    local_vars = {'obj': {'key': 'value'}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['key']", local_vars, 7)

def test_index_access_with_eight_recursion_depth():
    interpreter = JSInterpreter("obj['key']")
    local_vars = {'obj': {'key': 'value'}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['key']", local_vars, 8)
