import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_mutant_M141():
    interpreter = JSInterpreter('x = 10; y = x + 1', {'x': 5})
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('y = x + 1', {'x': 5}, allow_recursion=1)

# EQUIVALENT: M141: The change in the recursion level does not affect the observable behavior of the code.
