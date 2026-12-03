import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_assignment_with_invalid_expression():
    interpreter = JSInterpreter("")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("a = b + c", local_vars, allow_recursion=1)


def test_member_access_with_invalid_index_value_range_string():
    interpreter = JSInterpreter("")
    local_vars = {"a": [1, 2, 3]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("a['a']", local_vars, allow_recursion=1)





def test_member_access_with_nonexistent_attribute_in_array():
    interpreter = JSInterpreter("")
    local_vars = {"a": [1, 2, 3]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("a['b']", local_vars, allow_recursion=1)



def test_member_access_with_valid_object_and_attribute():
    interpreter = JSInterpreter("")
    local_vars = {"a": {"b": 42}}
    result = interpreter.interpret_expression("a.b", local_vars, allow_recursion=1)
    assert result == 42




def test_member_access_with_nonexistent_attribute_in_array():
    interpreter = JSInterpreter("")
    local_vars = {"a": [1, 2, 3]}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("a['b']", local_vars, allow_recursion=1)


