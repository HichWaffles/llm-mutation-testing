import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_assignment_with_invalid_expression():
    interpreter = JSInterpreter("")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("a = 1 +", local_vars, allow_recursion=True)

def test_function_call_with_invalid_expression():
    interpreter = JSInterpreter("")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("a = myfunc(1 +", local_vars, allow_recursion=True)





def test_member_access_with_invalid_index_type():
    interpreter = JSInterpreter("")
    local_vars = {"obj": [1, 2, 3]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['a']", local_vars, allow_recursion=True)






def test_member_access_with_invalid_index_value_range_string():
    interpreter = JSInterpreter("")
    local_vars = {"obj": [1, 2, 3]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['a']", local_vars, allow_recursion=True)


def test_member_access_with_invalid_index_value_range_none():
    interpreter = JSInterpreter("")
