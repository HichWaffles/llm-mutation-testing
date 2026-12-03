import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_function_call_with_empty_args():
    js = JSInterpreter('function foo() { return 42; }')
    local_vars = {}
    result = js.interpret_expression('foo()', local_vars, allow_recursion=True)
    assert result == 42

