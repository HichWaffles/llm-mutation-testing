import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_mutant_M120():
    interpreter = JSInterpreter("[]")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("splice(0, 1)", {}, 1)

# EQUIVALENT: M120: The mutant changes the logic of the splice method, but the original code does not handle it correctly.
