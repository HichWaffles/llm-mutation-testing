import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError



def test_member_access_with_valid_attribute_access():
    local_vars = {'obj': {'attr': 'value'}}
    interpreter = JSInterpreter("obj.attr")
    result = interpreter.interpret_expression("obj.attr", local_vars, True)
    assert result == "value"


