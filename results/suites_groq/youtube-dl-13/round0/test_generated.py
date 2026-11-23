import re
import urllib.parse

import pytest
from hypothesis import given, strategies as st

from youtube_dl.utils import urljoin


# ----------------------------------------------------------------------
# Simple deterministic tests covering each branch
# ----------------------------------------------------------------------


def test_path_bytes_is_decoded_and_joined():
    base = "http://example.com"
    path = b"some/path"
    assert urljoin(base, path) == "http://example.com/some/path"


def test_path_bytes_empty_after_decode_returns_none():
    base = "http://example.com"
    path = b""
    assert urljoin(base, path) is None


def test_path_not_string_returns_none():
    base = "http://example.com"
    path = 12345
    assert urljoin(base, path) is None


def test_empty_path_string_returns_none():
    base = "http://example.com"
    path = ""
    assert urljoin(base, path) is None


def test_absolute_path_is_returned_unchanged():
    # scheme:// form
    base = "http://example.com"
    path = "https://other.com/resource"
    assert urljoin(base, path) == path

    # protocol-relative form
    path = "//cdn.example.org/lib.js"
    assert urljoin(base, path) == path


def test_absolute_path_bytes_is_decoded_and_returned():
    base = "http://example.com"
    path = b"https://bytes.com/thing"
    assert urljoin(base, path) == "https://bytes.com/thing"


def test_invalid_base_string_returns_none():
    # Missing scheme
    base = "example.com"
    path = "rel/path"
    assert urljoin(base, path) is None

    # Unsupported scheme (ftp)
    base = "ftp://example.com"
    assert urljoin(base, path) is None


def test_base_bytes_is_decoded_and_used():
    base = b"http://example.com"
    path = "rel/path"
    assert urljoin(base, path) == "http://example.com/rel/path"


def test_both_base_and_path_bytes_are_decoded():
    base = b"http://example.com"
    path = b"rel/path"
    assert urljoin(base, path) == "http://example.com/rel/path"


def test_normal_join_matches_urllib_parse():
    base = "https://example.com/dir/"
    path = "sub/page.html"
    assert urljoin(base, path) == urllib.parse.urljoin(base, path)


# ----------------------------------------------------------------------
# Property‑based tests
# ----------------------------------------------------------------------


# Helper regex strategy for a valid HTTP/HTTPS base URL
http_base_regex = r'^(?:https?://)[A-Za-z0-9.-]+(?:/[A-Za-z0-9._%+-]*)*$'

# Helper regex strategy for a relative path (does NOT start with scheme:// or //)
relative_path_regex = r'^(?![a-zA-Z][a-zA-Z0-9+-.]*:?//).+$'


@given(
    base=st.from_regex(http_base_regex, fullmatch=True),
    path=st.from_regex(relative_path_regex, fullmatch=True).filter(lambda s: s != ""),
)
def test_urljoin_behaves_like_urllib_parse_for_valid_inputs(base, path):
    """For any valid http(s) base and a relative path, urljoin should equal urllib.parse.urljoin."""
    assert urljoin(base, path) == urllib.parse.urljoin(base, path)


@given(
    path=st.from_regex(r'^(?:[a-zA-Z][a-zA-Z0-9+-.]*:)?//.*$', fullmatch=True)
)
def test_absolute_path_is_returned_unchanged_for_any_base(path):
    """When the path looks like an absolute URL, urljoin returns it unchanged regardless of base."""
    # Use a variety of bases, including invalid ones, to ensure base is ignored.
    for base in ["http://example.com", "ftp://example.com", "invalid", b"http://example.com"]:
        assert urljoin(base, path) == path
