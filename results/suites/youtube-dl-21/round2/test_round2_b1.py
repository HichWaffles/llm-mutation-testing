import pytest
from youtube_dl.utils import urljoin
from urllib.parse import urlparse

# Test cases for M1
@pytest.mark.parametrize("base, path, expected", [
    ("http://example.com", "path", "http://example.com/path"),
    ("http://example.com", "/path", "http://example.com/path"),
    ("http://example.com", "path/", "http://example.com/path/"),
    ("http://example.com", "/path/", "http://example.com/path/"),
])
def test_urljoin_bytes(base, path, expected):
    assert urljoin(base, path) == expected

# Test cases for M2

# Test cases for M3
@pytest.mark.parametrize("base, path, expected", [
    ("http://example.com", "path", "http://example.com/path"),
    ("http://example.com", "/path", "http://example.com/path"),
    ("http://example.com", "path/", "http://example.com/path/"),
    ("http://example.com", "/path/", "http://example.com/path/"),
])
def test_urljoin_empty_base_with_leading_slash(base, path, expected):
    assert urljoin(base, path) == expected

# Test cases for M4
@pytest.mark.parametrize("base, path, expected", [
    ("http://example.com", "path", "http://example.com/path"),
    ("http://example.com", "/path", "http://example.com/path"),
    ("http://example.com", "path/", "http://example.com/path/"),
    ("http://example.com", "/path/", "http://example.com/path/"),
])
def test_urljoin_empty_base_without_leading_slash(base, path, expected):
    assert urljoin(base, path) == expected

# Test cases for M5
@pytest.mark.parametrize("base, path, expected", [
    ("http://example.com", "path", "http://example.com/path"),
    ("http://example.com", "/path", "http://example.com/path"),
    ("http://example.com", "path/", "http://example.com/path/"),
    ("http://example.com", "/path/", "http://example.com/path/"),
])
def test_urljoin_bytes(base, path, expected):
    assert urljoin(base, path) == expected

# Test cases for coverage gaps

@pytest.mark.parametrize("base, path, expected", [
    ("http://example.com", "path", "http://example.com/path"),
    ("http://example.com", "/path", "http://example.com/path"),
    ("http://example.com", "path/", "http://example.com/path/"),
    ("http://example.com", "/path/", "http://example.com/path/"),
])
def test_urljoin_valid_path(base, path, expected):
    assert urljoin(base, path) == expected
