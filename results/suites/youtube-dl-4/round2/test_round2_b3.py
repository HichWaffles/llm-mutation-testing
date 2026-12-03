import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_mutant_M3():
    interpreter = JSInterpreter("x = 5; y = x + 1", {"x": 5})
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("y = x + 1", None, 1)

# EQUIVALENT: M3: The mutant sets local_vars to None instead of the actual local_vars dictionary, which causes an ExtractorError when trying to access local_vars['x']
