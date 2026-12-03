import pytest
from youtube_dl.jsinterp import JSInterpreter, ExtractorError











def test_member_access_with_nonexistent_attribute_in_object_with_default_and_nonexistent_method_with_kwargs():
    interpreter = JSInterpreter('{}')
    local_vars = {'obj': {}}
