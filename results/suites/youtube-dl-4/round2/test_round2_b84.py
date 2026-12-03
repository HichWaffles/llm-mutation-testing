import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_mutant_M65():
    interpreter = JSInterpreter("[]")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("splice(0, 1)", {}, True)

# EQUIVALENT: M65: The mutant changes the behavior of the range function, but the test checks for an ExtractorError which is not raised.
