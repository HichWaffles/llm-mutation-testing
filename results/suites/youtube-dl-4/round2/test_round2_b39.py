import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_mutant_M126():
    interpreter = JSInterpreter("x = 10")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = 10 / 0", local_vars, allow_recursion=1)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = 10 / 0", local_vars, allow_recursion=0.5)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = 10 / 0", local_vars, allow_recursion=0.1)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = 10 / 0", local_vars, allow_recursion=0.01)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = 10 / 0", local_vars, allow_recursion=0.001)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = 10 / 0", local_vars, allow_recursion=0.0001)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = 10 / 0", local_vars, allow_recursion=0.00001)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = 10 / 0", local_vars, allow_recursion=0.000001)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = 10 / 0", local_vars, allow_recursion=0.0000001)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = 10 / 0", local_vars, allow_recursion=0.00000001)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = 10 / 0", local_vars, allow_recursion=0.000000001)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = 10 / 0", local_vars, allow_recursion=0.0000000001)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = 10 / 0", local_vars, allow_recursion=0.00000000001)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = 10 / 0", local_vars, allow_recursion=0.000000000001)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = 10 / 0", local_vars, allow_recursion=0.0000000000001)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = 10 / 0", local_vars, allow_recursion=0.00000000000001)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = 10 / 0", local_vars, allow_recursion=0.000000000000001)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = 10 / 0", local_vars, allow_recursion=0.0000000000000001)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = 10 / 0", local_vars, allow_recursion=0.00000000000000001)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = 10 / 0", local_vars, allow_recursion=0.000000000000000001)
