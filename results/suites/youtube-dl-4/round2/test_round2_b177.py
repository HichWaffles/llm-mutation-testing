import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_mutant_M101():
    interpreter = JSInterpreter('function f(a) { return a; }')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('f("1")', {}, 1)

# EQUIVALENT: M101: The mutant changes the condition to always be False, making the original code always return the value from local_vars, which is not the intended behavior.
