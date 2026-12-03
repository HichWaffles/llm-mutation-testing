import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError




def test_member_access_with_valid_function_name_and_no_args():
    interpreter = JSInterpreter('obj.length')
    local_vars = {'obj': ['a', 'b', 'c']}
    result = interpreter.interpret_expression('obj.length', local_vars, True)
    assert result == 3








