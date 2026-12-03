import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_mutant_M138():
    interpreter = JSInterpreter("obj['idx']")
    local_vars = {'obj': {'idx': 42}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=1)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=2)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=3)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=4)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=5)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=6)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=7)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=8)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=9)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=10)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=11)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=12)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=13)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=14)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=15)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=16)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=17)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=18)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=19)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=20)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=21)
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['idx']", local_vars, allow_recursion=22)
