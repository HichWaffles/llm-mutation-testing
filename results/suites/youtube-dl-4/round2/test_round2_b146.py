import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


def test_assignment_with_invalid_expression():
    interpreter = JSInterpreter('{"foo": [1, 2, 3]}')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('foo[0] = bar()', {}, True)




# Remove the following failing tests or fix them if possible based on the reference implementation.
