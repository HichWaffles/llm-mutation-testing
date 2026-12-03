import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_member_access_with_valid_object_and_attribute():
    interpreter = JSInterpreter('{"a": 1}', {'obj': {'a': 2}})
    result = interpreter.interpret_expression('obj.a', {}, True)
    assert result == 2










