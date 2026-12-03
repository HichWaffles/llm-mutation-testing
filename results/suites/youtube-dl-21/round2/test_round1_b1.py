import pytest
from youtube_dl.utils import urljoin

# Test cases for normal inputs
@pytest.mark.parametrize("base, path, expected", [
    ("http://example.com", "/path", "http://example.com/path"),
    ("https://example.com", "/path", "https://example.com/path"),
    ("http://example.com", "path", "http://example.com/path"),
    ("https://example.com", "path", "https://example.com/path"),
])
def test_urljoin_normal(base, path, expected):
    assert urljoin(base, path) == expected

# Edge case: empty base and non-empty relative URL with leading slash should return None
def test_urljoin_empty_base_with_leading_slash():
    result = urljoin("", "/foo")
    assert result is None

# Edge case: empty base and non-empty relative URL without leading slash should return None
def test_urljoin_empty_base_without_leading_slash():
    result = urljoin("", "foo")
    assert result is None

# Edge case: valid absolute URLs starting with scheme but missing '//' should not be modified
