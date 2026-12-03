import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_mutant_M105():
    interpreter = JSInterpreter('function foo(a, b) { return a + b; }')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('foo(1, 2)', {}, 1)

# EQUIVALENT: M105: The mutant changes the argument parsing, but the original code handles it correctly.
