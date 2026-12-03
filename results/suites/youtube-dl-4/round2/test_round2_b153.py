import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_mutant_M242():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('splice(0, 1)', {}, allow_recursion=1)

# EQUIVALENT: M242: The mutant replaces the loop with an empty loop, which does not raise an error but also does not perform any operation.
