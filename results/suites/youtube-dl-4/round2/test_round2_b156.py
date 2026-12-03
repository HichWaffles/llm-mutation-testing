import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_index_access_with_valid_input():
    interpreter = JSInterpreter("obj[0]", {"obj": [1, 2, 3]})
    assert interpreter.interpret_expression("obj[0]", {"obj": [1, 2, 3]}, 1) == 1






def test_empty_string_input():
    interpreter = JSInterpreter("", {})
    assert interpreter.interpret_expression("", {}, 0) is None
