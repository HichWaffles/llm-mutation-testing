import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_mutant_M116():
    interpreter = JSInterpreter("[]")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("splice(0, 1)", {}, True)

# EQUIVALENT: M116: The mutant changes the behavior of the splice method by using exponentiation instead of addition, which does not affect the observable behavior in this context.
