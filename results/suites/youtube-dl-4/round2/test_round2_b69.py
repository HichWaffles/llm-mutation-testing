import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


















def test_member_access_with_valid_expression_with_local_vars():
    interpreter = JSInterpreter('{"foo": "bar"}')
    local_vars = {'foo': 'baz'}
    result = interpreter.interpret_expression('foo', local_vars, True)
    assert result == "baz"


def test_member_access_with_valid_expression_with_local_vars_and_method_with_args():
    interpreter = JSInterpreter('{"foo": "bar"}')
    local_vars = {'foo': 'baz'}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('foo.join(",")', local_vars, True)

def test_member_access_with_valid_expression_with_local_vars_and_method_with_args_and_method():
    interpreter = JSInterpreter('{"foo": "bar"}')
    local_vars = {'foo': 'baz'}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('foo.join("").split(",")', local_vars, True)

def test_member_access_with_valid_expression_with_local_vars_and_method_with_args_and_method_with_args():
    interpreter = JSInterpreter('{"foo": "bar"}')
    local_vars = {'foo': 'baz'}
