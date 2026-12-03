import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

@pytest.fixture
def interpreter():
    return JSInterpreter("")


def test_member_access_with_valid_object_and_attribute(interpreter):
    interpreter._objects = {'obj': {'attr': 42}}
    result = interpreter.interpret_expression("obj.attr", {}, 1)
    assert result == 42



def test_member_access_with_invalid_function_name_error_message(interpreter):
    with pytest.raises(ExtractorError) as e:
        interpreter.interpret_expression("invalid_func()", {}, 1)
    assert "'invalid_func'" in str(e.value)
