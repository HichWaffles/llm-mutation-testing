import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_mutant_M156():
    interpreter = JSInterpreter("x = 10")
    local_vars = {'x': 5}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = (x + 1)", local_vars, allow_recursion=1)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = (x + 1)", local_vars, allow_recursion=0)

# EQUIVALENT: M156: The change in the recursion level does not affect the observable behavior of the code.
