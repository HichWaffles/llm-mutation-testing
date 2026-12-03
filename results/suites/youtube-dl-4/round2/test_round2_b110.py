import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    interpreter = JSInterpreter("")
    assert interpreter.interpret_expression("", {}, True) is None

def test_parentheses_expression():
    interpreter = JSInterpreter("(1 + 2)")
    assert interpreter.interpret_expression("(1 + 2)", {}, True) == 3

def test_assignment_operator():
    interpreter = JSInterpreter("a = 5")
    local_vars = {}
    assert interpreter.interpret_expression("a = 5", local_vars, True) == 5
    assert local_vars['a'] == 5

def test_member_access():
    interpreter = JSInterpreter("obj.length")
    local_vars = {'obj': [1, 2, 3]}
    assert interpreter.interpret_expression("obj.length", local_vars, True) == 3



def test_member_access_with_index():
    interpreter = JSInterpreter("obj[0]")
    local_vars = {'obj': [1, 2, 3]}
    assert interpreter.interpret_expression("obj[0]", local_vars, True) == 1





def test_member_access_with_nonexistent_key():
    interpreter = JSInterpreter("obj['nonexistent']")
    local_vars = {'obj': {}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['nonexistent']", local_vars, True)

def test_member_access_with_nonexistent_key_in_dict():
    interpreter = JSInterpreter("obj['nonexistent']")
    local_vars = {'obj': {'a': 1}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['nonexistent']", local_vars, True)

def test_member_access_with_nonexistent_key_in_list():
    interpreter = JSInterpreter("obj['nonexistent']")
    local_vars = {'obj': [1, 2, 3]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['nonexistent']", local_vars, True)

def test_member_access_with_nonexistent_key_in_tuple():
    interpreter = JSInterpreter("obj['nonexistent']")
    local_vars = {'obj': (1, 2, 3)}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['nonexistent']", local_vars, True)

def test_member_access_with_nonexistent_key_in_set():
    interpreter = JSInterpreter("obj['nonexistent']")
    local_vars = {'obj': {1, 2, 3}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['nonexistent']", local_vars, True)

def test_member_access_with_nonexistent_key_in_string():
    interpreter = JSInterpreter("obj['nonexistent']")
    local_vars = {'obj': 'abc'}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['nonexistent']", local_vars, True)

def test_member_access_with_nonexistent_key_in_bytes():
    interpreter = JSInterpreter("obj['nonexistent']")
    local_vars = {'obj': b'abc'}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['nonexistent']", local_vars, True)
