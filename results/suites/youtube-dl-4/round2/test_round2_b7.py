import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError

def test_member_access_with_nonexistent_attribute_in_array():
    interpreter = JSInterpreter("[]")
    local_vars = {}
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression("[]['nonexistent']", local_vars, allow_recursion=True)

# EQUIVALENT: M7: The condition checks for None instead of 'index', which does not change the observable behavior.
