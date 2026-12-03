import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_mutant_M99():
    interpreter = JSInterpreter("function add(a, b) { return a + b; }")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("add(1, 2)", {}, True)

# EQUIVALENT: M99: The mutant adds a condition that always evaluates to False, so it does not change the behavior.
