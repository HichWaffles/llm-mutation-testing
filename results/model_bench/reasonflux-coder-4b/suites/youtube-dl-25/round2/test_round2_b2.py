import pytest
from youtube_dl.utils import js_to_json
import re


def test_js_backslash_n_not_replaced():
    # The reference implementation does not replace \n with 'XXXX'
    assert js_to_json('a\\nb') != 'aXXXXb'
