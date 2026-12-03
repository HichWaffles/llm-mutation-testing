import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError















def test_member_access_with_nonexistent_object_nonexistent_method():
    interpreter = JSInterpreter('{}')
    local_vars = {}
