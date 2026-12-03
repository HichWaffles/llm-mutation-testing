import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError




def test_member_access_with_non_string_index_error_message():
    interpreter = JSInterpreter('{"a": [1]}')
    with pytest.raises(ExtractorError) as exc_info:
        interpreter.interpret_expression('a[\'0\'].toString()', {}, True)
    assert 'Unsupported JS expression' in str(exc_info.value)








