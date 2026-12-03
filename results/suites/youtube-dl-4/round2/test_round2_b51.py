import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_parentheses_with_leq_operator():
    interpreter = JSInterpreter("")
    
    # Mutant M191 expects this to fail because '<=' instead of '==' in parentheses handling.
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("((a + b) <= 5)", {"a": 2, "b": 3}, True)



# EQUIVALENT: M191: The condition change does not affect the observable behavior for normal inputs.
