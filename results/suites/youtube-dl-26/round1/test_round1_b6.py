import re
import pytest
from youtube_dl.utils import js_to_json

# Test cases for mutant M51

# Test cases for mutant M55
@pytest.mark.parametrize('input_code, expected_output', [
    ('010', '8'),
    ('000', '0'),
    ('017', '15'),
    ('020', '16'),
])
def test_js_to_json_mutant_M55(input_code, expected_output):
    assert js_to_json(input_code) == expected_output

# Test cases for mutant M56
@pytest.mark.parametrize('input_code, expected_output', [
    ('010', '8'),
    ('000', '0'),
    ('017', '15'),
    ('020', '16'),
])
def test_js_to_json_mutant_M56(input_code, expected_output):
    assert js_to_json(input_code) == expected_output

# Test cases for mutant M57

# Test cases for mutant M58

# Test cases for mutant M59

# Test cases for mutant M60
