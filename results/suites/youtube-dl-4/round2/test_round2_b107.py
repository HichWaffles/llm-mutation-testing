import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError





def test_member_access_with_nonexistent_attribute_in_array():
    interpreter = JSInterpreter('[]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('0.nonexistent', {}, True)

def test_function_call_without_arguments():
    interpreter = JSInterpreter('{"foo": "bar"}')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('foo()', {}, True)



# Remove or fix the following tests that are failing due to invalid assumptions
