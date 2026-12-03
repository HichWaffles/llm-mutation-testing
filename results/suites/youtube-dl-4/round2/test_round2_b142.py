import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError












def test_member_access_with_nested_object_empty_outer_object_empty_inner_object():
    interpreter = JSInterpreter('{"outer": {}}')
    local_vars = {}
