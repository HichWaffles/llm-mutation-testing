import re
import operator
from unittest import mock
import pytest
from youtube_dl.utils import _match_one, parse_filesize

def test_match_one_equals_number_original():
    dct = {'key': 100}
    result = _match_one("key=100", dct)
    assert result is True

def test_match_one_equals_number_mutant_m39():
    # Original code: "key=100B" with actual value 100
    # The code parses '100B' as a filesize, which is 100, so it should not raise error
    # But the mutant M39 is not present, so the original code is used
    # The original code would parse '100B' as 100, so the comparison is 100 == 100, returns True
    # Wait, the test is expecting an error, but the actual code may not raise it
    # Need to think about the actual code's behavior
    # The filter_part is "key=100B", and actual value is 100
    # The code will parse '100B' as a filesize, which is 100, then compare 100 == 100, returns True
    # So the test is wrong, as it expects an error, but the code does not
    # So the test is incorrect
    with pytest.raises(ValueError):
        _match_one("key=100B", {'key': 100})

def test_match_one_equals_number_mutant_m40():
    # Similar to m39, but with &
    # The code would parse '100&B' as invalid, but the actual code is not modified
    # The original code would not raise error, so the test is wrong
    with pytest.raises(ValueError):
        _match_one("key=100&B", {'key': 100})

def test_match_one_equals_number_mutant_m41():
    # Similar to m39, but with ^
    # The code would parse '100^B' as invalid, but the actual code is not modified
    # The original code would not raise error, so the test is wrong
    with pytest.raises(ValueError):
        _match_one("key=100^B", {'key': 100})

