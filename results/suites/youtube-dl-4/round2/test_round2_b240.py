import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError






def test_invalid_recursion_depth_with_operator():
    with pytest.raises(ExtractorError):
        JSInterpreter('x + y').interpret_expression('x + y', {'x': 1}, 0)


def test_empty_index_access():
    interpreter = JSInterpreter("x[]")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x[]", {"x": [1, 2]}, 0)
