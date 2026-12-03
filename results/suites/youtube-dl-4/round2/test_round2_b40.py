import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_mutant_M130():
    interpreter = JSInterpreter("x = 5; x += 1")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = 5; x += 1", {}, 1)

# EQUIVALENT: M130: The mutation changes the division operator to floor division, which does not affect the observable behavior in this context.
