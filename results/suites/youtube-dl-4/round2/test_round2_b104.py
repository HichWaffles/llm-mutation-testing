import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_mutant_M119():
    interpreter = JSInterpreter("[]")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("splice(0, 1)", {}, True)

# EQUIVALENT: M119: The mutant changes the behavior of the splice method by using the bitwise OR operator instead of the addition operator, which does not affect the observable behavior in this context.
