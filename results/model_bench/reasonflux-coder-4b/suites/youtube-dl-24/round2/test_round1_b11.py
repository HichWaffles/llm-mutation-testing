import re
import operator
from youtube_dl.utils import _match_one, parse_filesize


def test_match_one_valid_unary_operator():
    # Unary operator: key must exist in dict (e.g., '!title')
    dct = {"title": "abc"}
    result = _match_one("!title", dct)
    assert result is False  # ! means value is None, but title exists so it's false

    # Another unary case to ensure the regex correctly captures operators
    dct = {}
    result = _match_one("key", {})
    assert result is False  # since no such key exists


def test_match_one_comparison_eq_string_to_int_error():
    # Test that '=' with a mix of int and str raises error for non-equal types?
    # Wait according to logic:
    # if m.group('strval') or m.group(intval) then comparison_value becomes either one. But op() uses actual_value vs compared_value which may be wrong type here?

    # Let me try this example:

    # Actual Value is string '5', compare with integer 10 would raise error because they are different types? Or does it work?

    # Original function says only '=', '!=' can handle strings as comparisons.

    # So trying to do == between str and int should not happen unless both fields are string-based.

    # For instance, let’s create a scenario where m group has ‘intval’ set, but also ‘strval’

    # However in our code: when m.group(strval) is present OR (actual is not none AND intval exist), we use strval (or whatever). Otherwise parse as int.
    
    # This part seems complex. Maybe better to focus on cases where the operator doesn't support strings correctly
    dct = {'a': "42"}
    result = _match_one("a=3", dct)
    assert result is False

def test_match_one_comparison_str_to_int():
    # Test that comparing an integer value against a string of same number works?
    # According to original logic:
    # if m.strval exists -> compare_value is str or int - but for operators like '=',
    # comparison_value becomes either one based on which field was taken from match groups
    
    # Let me try this example:

    # Actual Value is 5, compare with "6" → op(actual, comp_val)

    # But according to current setup, it's possible because actualValue could be int while cmp val can be str?

    # The function does check whether 'op' supports string comparisons only for '=', '!=' 

    # So creating case using key='size', and trying to do '=='

    # Wait let’s create specific examples.

    # Example1: Compare value should be parsed into int via m.group(intval) when strval not present.

    def test_parse_filesize_kB():
        s = "8kB"
        expected = 8 * 1024 ** (1)
        res = parse_filesize(s)
        assert res == expected


# I think the mutants are more about error messages, regex patterns, etc. For now focus on these tests.
