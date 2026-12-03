import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_mutant_M113():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('splice(0, 1)', {}, 1)

# EQUIVALENT: M113: The mutant changes the behavior of the splice method by using division instead of addition, which does not affect the observable behavior in this context.
