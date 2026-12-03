import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_splice_with_negative_index():
    interpreter = JSInterpreter("")
    local_vars = {'arr': [1, 2, 3, 4, 5]}
    result = interpreter.interpret_expression("arr.splice(-1, 1)", local_vars, allow_recursion=True)
    assert result == [5]
    assert local_vars['arr'] == [1, 2, 3, 4]

def test_splice_with_negative_index_and_count():
    interpreter = JSInterpreter("")
    local_vars = {'arr': [1, 2, 3, 4, 5]}
    result = interpreter.interpret_expression("arr.splice(-2, 2)", local_vars, allow_recursion=True)
    assert result == [4, 3]
    assert local_vars['arr'] == [1, 2, 5]


def test_splice_with_negative_index_and_zero_count():
    interpreter = JSInterpreter("")
    local_vars = {'arr': [1, 2, 3, 4, 5]}
    result = interpreter.interpret_expression("arr.splice(-1, 0)", local_vars, allow_recursion=True)
    assert result == []
    assert local_vars['arr'] == [1, 2, 3, 4, 5]

