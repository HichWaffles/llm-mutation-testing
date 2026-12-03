import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError





def test_member_access_with_valid_index():
    interpreter = JSInterpreter('obj[0]')
    local_vars = {'obj': ['a', 'b']}
    result = interpreter.interpret_expression('obj[0]', local_vars, True)
    assert result == 'a'

def test_member_access_with_empty_index():
    interpreter = JSInterpreter('obj[]')
    local_vars = {'obj': ['a', 'b']}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('obj[]', local_vars, True)



def test_member_access_with_invalid_expression():
    interpreter = JSInterpreter('obj.join("a"')
    local_vars = {'obj': ['a', 'b']}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('obj.join("a"', local_vars, True)










