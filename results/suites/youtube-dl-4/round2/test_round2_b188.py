import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_mutant_M123():
    interpreter = JSInterpreter("obj['idx']")
    local_vars = {'obj': {'idx': 42}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=1)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=0)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=-1)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=100)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=1000)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=10000)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=100000)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=1000000)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=10000000)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=100000000)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=1000000000)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=10000000000)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=100000000000)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=1000000000000)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=10000000000000)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=100000000000000)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=1000000000000000)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=10000000000000000)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=100000000000000000)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=1000000000000000000)
