import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_mutant_M64():
    interpreter = JSInterpreter("[]")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("splice(0, 1)", {}, True)

# EQUIVALENT: M64: The mutant changes the range function to start from None, which is invalid and raises an ExtractorError
