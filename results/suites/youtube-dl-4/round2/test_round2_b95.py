import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_mutant_M98():
    interpreter = JSInterpreter("function foo(a, b) { return a + b; }")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("foo(1, 2)", local_vars, allow_recursion=1)

# EQUIVALENT: M98: The mutant sets argvals to None, which does not affect the function call.
