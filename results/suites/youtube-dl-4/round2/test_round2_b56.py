import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_mutant_M233():
    interpreter = JSInterpreter("x = 5")
    local_vars = {'x': 0}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = (x + 1)", local_vars, allow_recursion=1)
    assert local_vars['x'] == 0

# EQUIVALENT: M233: The mutant does not change the observable behaviour, as the recursion level is not reduced.
