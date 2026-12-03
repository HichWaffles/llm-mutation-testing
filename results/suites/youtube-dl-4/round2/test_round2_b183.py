import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_function_call_with_uppercase_ARGS():
    interpreter = JSInterpreter("function add(a, b) { return a + b; }")
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("add(1, 2)", {}, 1)

# EQUIVALENT: M107: The change does not affect the observable behaviour of the function call.
