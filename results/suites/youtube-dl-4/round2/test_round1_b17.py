import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError







def test_member_access_with_nonexistent_attribute_in_array():
    interpreter = JSInterpreter('[1]')
    with pytest.raises(ExtractorError) as excinfo:
        interpreter.interpret_expression('0.a', {}, True)
    assert 'Unsupported JS expression' in str(excinfo.value)

def test_function_call_without_arguments():
    interpreter = JSInterpreter("""
function foo() {
    return [1, 2];
}
""")
    local_vars = {}
    interpreter._functions['foo'] = lambda args: []
    
    result = interpreter.interpret_expression(
        'foo()', 
        local_vars,
        allow_recursion=True
    )
    assert result == []
