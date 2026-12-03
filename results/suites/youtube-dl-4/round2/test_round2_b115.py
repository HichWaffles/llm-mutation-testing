import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError






def test_function_call_without_arguments():
    interpreter = JSInterpreter('{"foo": "bar"}')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('foo()', {}, True)

