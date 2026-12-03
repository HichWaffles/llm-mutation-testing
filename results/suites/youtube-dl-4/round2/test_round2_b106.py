import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_mutant_M121():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('[].splice(0, 1)', {}, True)

# EQUIVALENT: M121: The mutant changes the behavior of the splice method by using the bitwise XOR operator instead of the addition operator, which does not change the observable behavior in this context.
