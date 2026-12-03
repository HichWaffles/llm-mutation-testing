import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError


    
def test_member_access_with_non_string_index():
    interpreter = JSInterpreter('[1, 2]')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('0[1]', local_vars, True)

def test_member_access_with_non_list_object():
    interpreter = JSInterpreter('"not a list"')
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('slice(0, 1)', local_vars, True)


# Remove the redundant tests
