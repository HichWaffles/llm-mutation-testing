import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError




def test_member_access_with_invalid_function_name():
    interpreter = JSInterpreter('{"a": []}')
    with pytest.raises(ExtractorError):
        interpreter.interpret_expression('a[\'reverse\']()', {}, True)

def test_member_access_with_invalid_function_name_error_message():
    interpreter = JSInterpreter('{"a": []}')
    with pytest.raises(ExtractorError) as exc_info:
        interpreter.interpret_expression('a[\'reverse\']()', {}, True)
    assert 'Unsupported JS expression' in str(exc_info.value)

def test_member_access_with_invalid_function_name_error_message_2():
    interpreter = JSInterpreter('{"a": []}')
    with pytest.raises(ExtractorError) as exc_info:
        interpreter.interpret_expression('a[\'reverse\']()', {}, True)
    assert 'Unsupported JS expression' in str(exc_info.value)

def test_member_access_with_invalid_function_name_error_message_3():
    interpreter = JSInterpreter('{"a": []}')
    with pytest.raises(ExtractorError) as exc_info:
        interpreter.interpret_expression('a[\'reverse\']()', {}, True)
    assert 'Unsupported JS expression' in str(exc_info.value)

def test_member_access_with_invalid_function_name_error_message_4():
    interpreter = JSInterpreter('{"a": []}')
    with pytest.raises(ExtractorError) as exc_info:
        interpreter.interpret_expression('a[\'reverse\']()', {}, True)
    assert 'Unsupported JS expression' in str(exc_info.value)

def test_member_access_with_invalid_function_name_error_message_5():
    interpreter = JSInterpreter('{"a": []}')
    with pytest.raises(ExtractorError) as exc_info:
        interpreter.interpret_expression('a[\'reverse\']()', {}, True)
    assert 'Unsupported JS expression' in str(exc_info.value)

# Remove the following tests as they are incorrect
# def test_member_access_with_invalid_function_name_error_message_6():
#     interpreter = JSInterpreter('{"a": []}')
#     with pytest.raises(ExtractorError) as exc_info:
#         interpreter.interpret_expression('a[\'reverse\']()', {}, True)
#     assert 'Unsupported JS expression' in str(exc_info.value)
#
# def test_member_access_with_invalid_function_name_error_message_7():
#     interpreter = JSInterpreter('{"a": []}')
#     with pytest.raises(ExtractorError) as exc_info:
#         interpreter.interpret_expression('a[\'reverse\']()', {}, True)
#     assert 'Unsupported JS expression' in str(exc_info.value)
#
# def test_member_access_with_invalid_function_name_error_message_8():
