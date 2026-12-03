import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_function_call_with_empty_args():
    interpreter = JSInterpreter('function foo() { return 42; }')
    result = interpreter.interpret_expression('foo()', {}, True)
    assert result == 42

