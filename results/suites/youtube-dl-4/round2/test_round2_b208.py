import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError






def test_index_access_with_valid_length_method():
    interpreter = JSInterpreter('x.length')
    local_vars = {'x': [1, 2, 3]}
    assert interpreter.interpret_expression('x.length', local_vars, allow_recursion=True) == 3



def test_member_access_with_valid_object_and_attribute():
    interpreter = JSInterpreter('x.y')
    local_vars = {'x': {'y': 42}}
    assert interpreter.interpret_expression('x.y', local_vars, allow_recursion=True) == 42







def test_member_access_with_valid_length_method():
    interpreter = JSInterpreter('x.length')
    local_vars = {'x': [1, 2, 3]}
    assert interpreter.interpret_expression('x.length', local_vars, allow_recursion=True) == 3



def test_member_access_with_valid_object_and_attribute():
    interpreter = JSInterpreter('x.y')
    local_vars = {'x': {'y': 42}}
    assert interpreter.interpret_expression('x.y', local_vars, allow_recursion=True) == 42


