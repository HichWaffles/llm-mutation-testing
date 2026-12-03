import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_member_access_with_non_string_method():
    interpreter = JSInterpreter('{"method": "splice"}')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('method()', local_vars, allow_recursion=True)





def test_function_call_without_arguments():
    interpreter = JSInterpreter('{"function": "splice"}')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('function()', local_vars, allow_recursion=True)

def test_mutant_M212():
    interpreter = JSInterpreter('{"method": "splice"}')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('method()', local_vars, allow_recursion=True)
