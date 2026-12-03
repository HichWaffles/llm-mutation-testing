import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_empty_expression():
    interpreter = JSInterpreter("")
    local_vars = {}
    result = interpreter.interpret_expression("", local_vars, allow_recursion=0)
    assert result is None











def test_invalid_expression():
    interpreter = JSInterpreter("x = 1 + 2")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = 1 + 2", local_vars, allow_recursion=1)

def test_invalid_expression_with_local_vars():
    interpreter = JSInterpreter("x = 1 + 2")
    local_vars = {'x': 1}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("x = 1 + 2", local_vars, allow_recursion=1)

def test_invalid_member_access():
    interpreter = JSInterpreter("obj['key']")
    local_vars = {'obj': {}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['key']", local_vars, allow_recursion=0)

def test_invalid_member_access_with_local_vars():
    interpreter = JSInterpreter("obj['key']")
    local_vars = {'obj': {}, 'obj': {}}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("obj['key']", local_vars, allow_recursion=0)

def test_invalid_function_call():
    interpreter = JSInterpreter("func(1, 2)")
    local_vars = {'func': lambda x, y: x + y}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("func(1, 2)", local_vars, allow_recursion=1)

def test_invalid_function_call_with_local_vars():
    interpreter = JSInterpreter("func(1, 2)")
    local_vars = {'func': lambda x, y: x + y, 'func': lambda x, y: x + y}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("func(1, 2)", local_vars, allow_recursion=1)

def test_invalid_function_call_with_no_args():
    interpreter = JSInterpreter("func()")
    local_vars = {'func': lambda: 42}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("func()", local_vars, allow_recursion=1)

def test_invalid_function_call_with_no_args_and_local_vars():
    interpreter = JSInterpreter("func()")
    local_vars = {'func': lambda: 42, 'func': lambda: 42}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("func()", local_vars, allow_recursion=1)
