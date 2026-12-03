import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError









def test_assignment_with_invalid_expression():
    interpreter = JSInterpreter('')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('a = 1 +', local_vars, allow_recursion=True)

