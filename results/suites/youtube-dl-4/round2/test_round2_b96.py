import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_mutant_M100():
    interpreter = JSInterpreter("function f(x) { return x; }")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("f(1, 2)", {}, 1)

# EQUIVALENT: M100: The mutant replaces the argument parsing logic with a fixed tuple of None, which does not affect the function call.
