import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError





def test_member_function_call_with_extra_arguments_error_message():
    js = JSInterpreter('')
    local_vars = {}
    with pytest.raises(ExtractorError) as exc_info:
        js.interpret_expression('unknown(a, b)', local_vars, allow_recursion=True)
    assert 'Unsupported JS expression' in str(exc_info.value)



def test_index_access_with_object_method_and_non_integer_index():
    js = JSInterpreter('{"a": [1, 2, 3]}')
    local_vars = {'obj': []}
    with pytest.raises(ExtractorError):
        js.interpret_expression('obj.reverse()[\'0\']', local_vars, allow_recursion=True)

# Remove or fix the following tests
