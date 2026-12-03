import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError





def test_member_access_with_nonexistent_attribute_in_array():
    interpreter = JSInterpreter('["a", "b", "c"]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('0.nonexistentAttribute', {}, True)

def test_function_call_without_arguments():
    interpreter = JSInterpreter('{"foo": "bar"}')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('foo()', {}, True)





def test_member_access_with_nonexistent_attribute_in_number():
    interpreter = JSInterpreter('123')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('123.nonexistentAttribute', {}, True)




def test_member_access_with_nonexistent_attribute_in_array():
    interpreter = JSInterpreter('["a", "b", "c"]')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('0.nonexistentAttribute', {}, True)







