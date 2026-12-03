import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_mutant_M134():
    interpreter = JSInterpreter("x = 5; x = x + 1", {"x": 5})
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = x + 1", {"x": 5}, allow_recursion=0)

# EQUIVALENT: M134: The mutant changes the recursion limit to a non-positive value, which should raise an ExtractorError.
