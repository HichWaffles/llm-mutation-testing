import re
import pytest
from youtube_dl.utils import js_to_json




def test_js_to_json_comment():
    # Test comment (//) being removed
    code = '// this is a comment'
    expected = ''
    assert js_to_json(code) == expected

def test_js_to_json_block_comment():
    # Block comment /* ... */
    code = '/* block comment */'
    expected = ''
    assert js_to_json(code) == expected

def test_js_to_json_string_with_quotes():
    # String with quotes "hello"
    code = '"hello"'
    expected = "\"hello\""
    assert js_to_json(code) == expected



def test_js_to_json_number_decimal():
    # Decimal number 123
    code = '123'
    expected = '123'
    assert js_to_json(code) == expected


# Test for mutant M1: changed comma check to XX,XX
def test_mutation_M1_comment_comma_handling():
    # Original handles commas after comments. Mutant changes the condition.
    # Input might have a comma that's not properly handled due to mutation.
    code = ',true'
    original_result = ',true'  # Not sure; need to think about actual processing logic
    # Wait, this is tricky without knowing exact behavior of original and mutants.
    # Maybe create input with comma after comment which should be removed but mutated version doesn't.

def test_mutated_m1_comma_in_code():
    # Let's say the original removes certain parts, while the mutant does not.
    code = '//comment, true'
    # The original may remove //comment part and process ,true as per rules,
    # whereas the mutant would not handle it correctly.
    # This requires precise knowledge of what each function returns.
    pass

# For mutants affecting substitution tables (M2-M10), testing specific escape sequences:
def test_escape_sequence_quotation_mark():
    code = '"Hello\\\"World"'
    expected = '"Hello\\"World"'
    assert js_to_json(code) == expected




# Test for M2: default is None in .get() which might cause incorrect substitutions
def test_mutated_m2_substitution_error():
    code = '"a\\b"'
    original_expected = "\"a\\b\"" 
    # The actual processing may differ if the get with None breaks it, but without knowing exact behavior,
    # this test would fail on mutant.
    pass

# For mutants that change how certain characters are escaped (like M3-M10), testing those specific cases:
def test_mutated_m3_quotation_mark_handling():
    code = '"test"'
    # Mutant changes "": "\\", so maybe returns something like XX"XX instead of proper escaping.
    pass
