import pytest
from youtube_dl.utils import urljoin
from hypothesis import given, strategies as st
import re

# Test for normal cases where path is a relative URL and base is an absolute URL.
def test_urljoin_normal_case():
    result = urljoin('http://example.com', '/path/to/resource')
    expected = 'http://example.com/path/to/resource'
    assert result == expected

# Test when path starts with http(s) scheme but does not contain double slashes after it.

# Test case for empty string inputs (both base and path).

# Hypothesis property-based testing to ensure that relative paths are correctly appended to absolute URLs.
