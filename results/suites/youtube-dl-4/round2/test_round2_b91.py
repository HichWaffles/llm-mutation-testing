import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_splice_with_negative_howMany():
    interpreter = JSInterpreter('[]')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('splice(0, -1)', local_vars, allow_recursion=True)


def test_splice_with_howMany_greater_than_length():
    interpreter = JSInterpreter('[1]')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('splice(0, 2)', local_vars, allow_recursion=True)


@pytest.mark.parametrize("howMany", [None, "abc"])
def test_splice_with_non_integer_howMany(howMany):
    interpreter = JSInterpreter('[]')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression(f'splice(0, {howMany})', local_vars, allow_recursion=True)


@pytest.mark.parametrize("index", [-1, None])
def test_splice_with_non_integer_index(index):
    interpreter = JSInterpreter('[]')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression(f'splice({index}, 1)', local_vars, allow_recursion=True)






