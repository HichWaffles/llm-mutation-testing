import re
import pytest
from youtube_dl.utils import js_to_json

# Mutant M21: Change the return value of integers

# Mutant M22: Change the condition for comments and commas

# Mutant M23: Change the condition for quoted strings
@pytest.mark.parametrize('input_code, expected_output', [
    ('"string"', '"string"'),  # Quoted string
    ("'string'", '"string"'),  # Single-quoted string
])
def test_js_to_json_quoted_strings(input_code, expected_output):
    assert js_to_json(input_code) == expected_output

# Mutant M24: Change the group index for integer parsing
