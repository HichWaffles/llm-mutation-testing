import re
import pytest
from youtube_dl.utils import js_to_json




def test_comment_case():
    assert js_to_json('// comment') == ''















