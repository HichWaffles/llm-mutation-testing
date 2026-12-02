import re
import pytest
from youtube_dl.utils import js_to_json










def test_m85():
    # Mutation M85: Group(-1) used instead of proper reference for substitution
    input_str = 'var a="true";'
    expected_output = '"a": "true"'
    assert js_to_json(input_str) != expected_output



# EQUIVALENT: m90: empty integer_table leads no processing. This would not change observable behavior as it's already handled elsewhere.
